#!/usr/bin/python
# coding: utf8

try:
    import mock
except ImportError:
    from unittest import mock

import geocoder
from geocoder.google_elevation import ElevationResult


def _mock_response(payload):
    response = mock.Mock()
    response.status_code = 200
    response.url = 'https://maps.googleapis.com/maps/api/elevation/json'
    response.json.return_value = payload
    response.raise_for_status.return_value = None
    return response


def test_google_elevation_sea_level():
    payload = {
        'results': [
            {
                'elevation': 0,
                'location': {'lat': 38.19, 'lng': -121.93},
                'resolution': 9.543951988220215,
            }
        ],
        'status': 'OK',
    }
    with mock.patch('requests.Session.get', return_value=_mock_response(payload)):
        g = geocoder.google((38.19, -121.93), method='elevation', key='mock')

    assert g.ok is True
    assert g.current_result.ok is True
    assert g.status == 'OK'
    assert g.current_result.status == 'OK'
    assert g.elevation == 0
    assert g.meters == 0
    assert g.feet == 0.0
    assert g.json['ok'] is True
    assert g.json['status'] == 'OK'
    assert g.json['elevation'] == 0
    assert g.json['meters'] == 0
    assert g.json['feet'] == 0.0


def test_google_elevation_below_sea_level():
    result = ElevationResult({'elevation': -10.5, 'resolution': 9.5})
    assert result.ok is True
    assert result.status == 'OK'
    assert result.meters == -10.5
    assert result.feet == -34.4


def test_google_elevation_missing():
    result = ElevationResult({'resolution': 9.5})
    assert result.ok is False
    assert result.status == 'ERROR - No Elevation found'
    assert result.meters is None
    assert result.feet is None
