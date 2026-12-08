"""Tidslogikk som må være identisk i API (Python) og statisk modus (web/src/data/temporal.js)."""
from __future__ import annotations

from datetime import date


def interpolate(day: date, prev: dict | None, nxt: dict | None) -> dict | None:
    """Posisjon for en dag ut fra nærmeste kjente punkt før (prev, dag <= day) og etter (nxt, dag > day).

    Regler:
      * prev og nxt: lineær interpolasjon i lon/lat; status/presisjon fra prev.
      * bare prev: holdes uendret dersom hold_days er None eller dagen er innenfor hold_days.
      * ellers: ingen egen posisjon (klienten avleder fra over-/underordnet).
    """
    if prev is None:
        return None
    if prev["day"] == day:
        return dict(lon=prev["lon"], lat=prev["lat"], status=prev["status"], precision=prev["precision"],
                    mode="known", anchor=prev["day"].isoformat())
    if nxt is not None:
        span = (nxt["day"] - prev["day"]).days
        t = (day - prev["day"]).days / span if span else 0.0
        return dict(lon=round(prev["lon"] + (nxt["lon"] - prev["lon"]) * t, 4),
                    lat=round(prev["lat"] + (nxt["lat"] - prev["lat"]) * t, 4),
                    status=prev["status"], precision=prev["precision"], mode="interpolated",
                    anchor=prev["day"].isoformat())
    hold = prev.get("hold_days")
    if hold is None or (day - prev["day"]).days <= hold:
        return dict(lon=prev["lon"], lat=prev["lat"], status=prev["status"], precision=prev["precision"],
                    mode="held", anchor=prev["day"].isoformat())
    return None


def frontline_pair(day: date, lines: list[dict]) -> dict:
    """Finn frontlinjene før/etter dagen og andelen t mellom dem (klienten morfer)."""
    prev = nxt = None
    for ln in lines:
        if ln["day"] <= day:
            prev = ln
        elif nxt is None:
            nxt = ln
    if prev is None:
        return dict(prev=None, next=lines[0] if lines else None, t=0.0)
    if nxt is None:
        return dict(prev=prev, next=None, t=0.0)
    span = (nxt["day"] - prev["day"]).days
    return dict(prev=prev, next=nxt, t=round((day - prev["day"]).days / span, 4) if span else 0.0)
