from __future__ import annotations

from pathlib import Path

from pyproj import CRS
from shapely.geometry import LineString, Point, box

from app.core.models import (
    LoadedPolygon,
    Mission,
    OperationalZone,
    PlannerSettings,
    PlanningResult,
    Profile,
    TakeoffSite,
)
from app.ui.main_window import _homes_for_recalculation, _result_geojson


def _sample_result() -> PlanningResult:
    crs = CRS.from_epsg(32647)
    polygon = box(500000, 5800000, 501000, 5801000)
    settings = PlannerSettings(working_crs=crs, speed_mps=5.0)
    home = TakeoffSite(1, Point(500100, 5800100), 812.0, 2.5, 0.7)
    profile = Profile(1, 0.0, LineString([(500100, 5800200), (500900, 5800200)]))
    mission = Mission(
        id=1,
        profiles=[profile],
        route_points=[Point(500120, 5800200), Point(500880, 5800200)],
        route_length_m=1600.0,
        estimated_time_min=8.4,
        status="OK",
        zone=polygon,
        zone_id=1,
        home_id=1,
        terrain_elevations_m=[815.0, 842.0],
        nominal_side_m=250.0,
    )
    zone = OperationalZone(
        id=1,
        home=home,
        geometry=polygon,
        profiles=[profile],
        missions=[mission],
        relief_m=30.0,
        nominal_side_m=750.0,
        status="OK",
    )
    return PlanningResult(
        polygon=LoadedPolygon(
            source_path=Path("dummy.geojson"),
            source_crs=crs,
            working_crs=crs,
            geometry=polygon,
        ),
        home_working=home.point,
        settings=settings,
        profiles=[profile],
        missions=[mission],
        takeoff_sites=[home],
        zones=[zone],
    )


def test_homes_for_recalculation_uses_override_when_present() -> None:
    result = _sample_result()

    homes = _homes_for_recalculation(result, {1: (51.5, 92.25)})

    assert homes == [(51.5, 92.25)]


def test_result_geojson_contains_popup_html_for_map_inspection() -> None:
    geojson = _result_geojson(_sample_result())
    popup_values = [
        feature["properties"].get("popup_html")
        for feature in geojson["features"]
        if "properties" in feature
    ]

    assert any(value and 'class="map-popup"' in value for value in popup_values)
    assert any(value and "<td>Home</td><td>1</td>" in value for value in popup_values)
    assert any(value and "<svg" in value for value in popup_values)
    mission_polygons = [
        feature
        for feature in geojson["features"]
        if feature.get("properties", {}).get("kind") == "zone"
    ]
    assert mission_polygons
    assert "label_lat" in mission_polygons[0]["properties"]
    assert "label_lon" in mission_polygons[0]["properties"]
