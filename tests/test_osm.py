#!/usr/bin/python
# coding: utf8
try:
    import mock
except ImportError:
    from unittest import mock

import geocoder

location = 'Ottawa, Ontario'
city = 'Ottawa'
ottawa = (45.4215296, -75.6971930)


def _mock_osm_response():
    response = mock.Mock()
    response.status_code = 200
    response.url = 'https://nominatim.openstreetmap.org/search'
    response.json.return_value = [
        {
            'lat': '45.421106',
            'lon': '-75.690308',
            'display_name': 'Ottawa, Ontario, Canada',
            'address': {'city': 'Ottawa', 'state': 'Ontario', 'country': 'Canada'},
        }
    ]
    response.raise_for_status.return_value = None
    return response


def test_osm():
    g = geocoder.osm(location)
    assert g.ok
    osm_count, fields_count = g.debug()[0]
    assert osm_count >= 3
    assert fields_count >= 21


def test_osm_reverse():
    g = geocoder.osm(ottawa, method='reverse')
    assert g.ok


def test_multi_results():
    g = geocoder.osm(location, maxRows='5')
    assert len(g) == 5


def test_detailed_query():
    g = geocoder.osm("", postalcode="45326", street="Ellernstraße", method="details")
    assert g.postal == "45326"
    assert "ellern" in g.street.lower()
    assert g.ok


def test_osm_default_user_agent_header():
    with mock.patch(
        'requests.Session.get', return_value=_mock_osm_response()
    ) as mock_get:
        g = geocoder.osm('Berlin')
    assert g.ok
    sent_headers = mock_get.call_args[1]['headers']
    assert sent_headers.get('User-Agent')
    assert 'python-requests' not in sent_headers['User-Agent']


def test_osm_reverse_and_details_user_agent_header():
    with mock.patch(
        'requests.Session.get', return_value=_mock_osm_response()
    ) as mock_get:
        g_rev = geocoder.osm(ottawa, method='reverse', user_agent='MyApp/1.0')
        rev_headers = mock_get.call_args[1]['headers']
        g_det = geocoder.osm(
            '',
            postalcode='45326',
            street='Ellernstrasse',
            method='details',
            user_agent='MyApp/1.0',
        )
        det_headers = mock_get.call_args[1]['headers']
        det_params = mock_get.call_args[1]['params']

    assert g_rev.ok
    assert rev_headers['User-Agent'] == 'MyApp/1.0'
    assert g_det.ok
    assert det_headers['User-Agent'] == 'MyApp/1.0'
    assert 'user_agent' not in det_params


def test_osm_custom_headers_override_user_agent():
    with mock.patch(
        'requests.Session.get', return_value=_mock_osm_response()
    ) as mock_get:
        g = geocoder.osm('Berlin', headers={'User-Agent': 'CustomHeader/2.0'})

    assert g.ok
    assert mock_get.call_args[1]['headers']['User-Agent'] == 'CustomHeader/2.0'

