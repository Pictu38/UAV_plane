# -*- coding: utf-8 -*-
from __future__ import annotations

import pytest

from app.ui.map_view import (
    DEFAULT_BASEMAP_ID,
    MapView,
    basemap_choices,
    build_map_document,
)


def test_build_map_document_includes_selected_basemap_and_overlay() -> None:
    document = build_map_document(
        {"type": "FeatureCollection", "features": []},
        terrain_overlay=("data:image/png;base64,abc", [[50.0, 90.0], [51.0, 91.0]]),
        basemap_id="esri_satellite",
    )

    assert "esri_satellite" in document
    assert "World_Imagery/MapServer/tile/{z}/{y}/{x}" in document
    assert "data:image/png;base64,abc" in document
    assert '"bounds": [[50.0, 90.0], [51.0, 91.0]]' in document


def test_basemap_choices_start_with_default_choice() -> None:
    choices = basemap_choices()

    assert choices
    assert choices[0][1] == DEFAULT_BASEMAP_ID


def test_build_map_document_rejects_unknown_basemap() -> None:
    with pytest.raises(ValueError, match="Unknown basemap id"):
        build_map_document(
            {"type": "FeatureCollection", "features": []},
            basemap_id="copernicus",
        )


def test_map_view_exposes_mission_context_signal_and_export_hooks() -> None:
    assert hasattr(MapView, "missionContextRequested")
    document = build_map_document({"type": "FeatureCollection", "features": []})
    assert "__MISSION_COLORS__" not in document
    assert "prepareMissionExport" in document
    assert "restoreMissionExport" in document
