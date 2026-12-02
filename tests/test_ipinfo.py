#!/usr/bin/python
# coding: utf8

try:
    import mock
except ImportError:
    from unittest import mock

import geocoder

location = '99.240.181.199'


def _mock_response(payload):
    response = mock.Mock()
    response.status_code = 200
    response.url = 'http://ipinfo.io/json'
    response.json.return_value = payload
    response.raise_for_status.return_value = None
    return response


def test_ipinfo():
    g = geocoder.ipinfo(location)
    assert g.ok
    osm_count, fields_count = g.debug()[0]
    assert osm_count >= 4
    assert fields_count >= 12


def test_ipinfo_valid_mock():
    payload = {
        'ip': '99.240.181.199',
        'city': 'Toronto',
        'region': 'Ontario',
        'country': 'CA',
        'loc': '43.6532,-79.3832',
        'postal': 'M5V',
    }
    with mock.patch('requests.Session.get', return_value=_mock_response(payload)):
        g = geocoder.ipinfo(location)

    assert g.ok is True
    assert g.current_result.ok is True
    assert g.json['ok'] is True
    assert g.city == 'Toronto'


def test_ipinfo_bogon_not_ok():
    payload = {'ip': '127.0.0.1', 'bogon': True}
    with mock.patch('requests.Session.get', return_value=_mock_response(payload)):
        g = geocoder.ipinfo('127.0.0.1')

    assert g.ok is False
    assert g.status == 'ERROR - No results found'


def test_ipinfo_missing_loc_not_ok():
    payload = {'ip': '192.0.2.1'}
    with mock.patch('requests.Session.get', return_value=_mock_response(payload)):
        g = geocoder.ipinfo('192.0.2.1')

    assert g.ok is False
    assert g.status == 'ERROR - No results found'


def test_ipinfo_error_payload_not_ok():
    payload = {
        'status': 404,
        'error': {
            'title': 'Wrong ip',
            'message': 'Please provide a valid IP address',
        },
    }
    with mock.patch('requests.Session.get', return_value=_mock_response(payload)):
        g = geocoder.ipinfo('invalid')

    assert g.ok is False
    assert g.status == 'Please provide a valid IP address'
