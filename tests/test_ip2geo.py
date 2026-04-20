#!/usr/bin/python
# coding: utf8

import geocoder

location = '8.8.8.8'


def test_ip2geo():
    """Expected result from ip2geo"""
    g = geocoder.ip2geo(location, key='test-api-key')
    assert g.ok
    assert g.address
    assert g.city
    assert g.country
