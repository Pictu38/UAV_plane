# -*- coding: utf-8 -*-
from __future__ import annotations

import pytest
from pyproj import CRS
from shapely.geometry import Point, box

from app.core.models import PlannerSettings, TerrainSample
from app.core.planner import _transform_override_homes


class _TerrainStub:
    def sample(self, point: Point) -> TerrainSample:
        return TerrainSample(
            elevation_m=1000.0 + point.x / 1000.0,
            slope_deg=3.0,
            roughness_m=0.5,
        )


def test_override_home_can_stay_inside_polygon_when_allowed() -> None:
    polygon = box(0.0, 0.0, 1000.0, 1000.0)
    settings = PlannerSettings(
        working_crs=CRS.from_epsg(3857),
        home_search_buffer_m=200.0,
    )

    homes = _transform_override_homes(
        [(0.0045, 0.0045)],
        polygon,
        _TerrainStub(),
        settings,
        allow_home_inside_polygon=True,
    )

    assert homes is not None
    assert len(homes) == 1
    assert polygon.covers(homes[0].point)


def test_override_home_outside_buffer_snaps_to_permitted_area() -> None:
    polygon = box(0.0, 0.0, 1000.0, 1000.0)
    settings = PlannerSettings(
        working_crs=CRS.from_epsg(3857),
        home_search_buffer_m=200.0,
    )

    homes = _transform_override_homes(
        [(0.02, 0.02)],
        polygon,
        _TerrainStub(),
        settings,
        allow_home_inside_polygon=False,
    )

    assert homes is not None
    assert len(homes) == 1
    assert not polygon.covers(homes[0].point)
    assert polygon.buffer(settings.home_search_buffer_m).covers(homes[0].point)


def test_override_home_inside_polygon_requires_explicit_permission() -> None:
    polygon = box(0.0, 0.0, 1000.0, 1000.0)
    settings = PlannerSettings(
        working_crs=CRS.from_epsg(3857),
        home_search_buffer_m=200.0,
    )

    with pytest.raises(ValueError, match="внутри участка"):
        _transform_override_homes(
            [(0.0045, 0.0045)],
            polygon,
            _TerrainStub(),
            settings,
            allow_home_inside_polygon=False,
        )
