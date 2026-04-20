#!/usr/bin/python
# coding: utf8

from __future__ import absolute_import

import logging

from geocoder.base import OneResult, MultipleResultsQuery


class Ip2geoResult(OneResult):

    def _get_nested(self, *keys):
        """Safely traverse nested dicts in self.raw."""
        value = self.raw
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return None
        return value

    @property
    def lat(self):
        return self._get_nested('continent', 'country', 'city', 'latitude')

    @property
    def lng(self):
        return self._get_nested('continent', 'country', 'city', 'longitude')

    @property
    def address(self):
        if self.city:
            return u'{0}, {1}, {2}'.format(self.city, self.state, self.country)
        elif self.state:
            return u'{0}, {1}'.format(self.state, self.country)
        elif self.country:
            return u'{0}'.format(self.country)
        else:
            return u''

    @property
    def ip(self):
        return self.raw.get('ip')

    @property
    def ip_type(self):
        return self.raw.get('type')

    @property
    def is_eu(self):
        return self.raw.get('is_eu')

    @property
    def continent(self):
        return self._get_nested('continent', 'name')

    @property
    def continent_code(self):
        return self._get_nested('continent', 'code')

    @property
    def country(self):
        return self._get_nested('continent', 'country', 'name')

    @property
    def country_code(self):
        return self._get_nested('continent', 'country', 'code')

    @property
    def phone_code(self):
        return self._get_nested('continent', 'country', 'phone_code')

    @property
    def capital(self):
        return self._get_nested('continent', 'country', 'capital')

    @property
    def tld(self):
        return self._get_nested('continent', 'country', 'tld')

    @property
    def state(self):
        return self._get_nested('continent', 'country', 'subdivision', 'name')

    @property
    def state_code(self):
        return self._get_nested('continent', 'country', 'subdivision', 'code')

    @property
    def city(self):
        return self._get_nested('continent', 'country', 'city', 'name')

    @property
    def continent_geoname_id(self):
        return self._get_nested('continent', 'geoname_id')

    @property
    def country_geoname_id(self):
        return self._get_nested('continent', 'country', 'geoname_id')

    @property
    def city_geoname_id(self):
        return self._get_nested('continent', 'country', 'city', 'geoname_id')

    @property
    def metro_code(self):
        return self._get_nested('continent', 'country', 'city', 'metro_code')

    @property
    def accuracy_radius(self):
        return self._get_nested('continent', 'country', 'city', 'accuracy_radius')

    @property
    def postal(self):
        return self._get_nested('continent', 'country', 'city', 'postal_code')

    @property
    def timezone(self):
        return self._get_nested('continent', 'country', 'city', 'timezone', 'name')

    @property
    def time_now(self):
        return self._get_nested('continent', 'country', 'city', 'timezone', 'time_now')

    @property
    def flag_emoji(self):
        return self._get_nested('continent', 'country', 'flag', 'emoji')

    @property
    def flag_emoji_unicode(self):
        return self._get_nested('continent', 'country', 'flag', 'emoji_unicode')

    @property
    def flag_img(self):
        return self._get_nested('continent', 'country', 'flag', 'img')

    @property
    def currency_name(self):
        return self._get_nested('continent', 'country', 'currency', 'name')

    @property
    def currency_code(self):
        return self._get_nested('continent', 'country', 'currency', 'code')

    @property
    def currency_symbol(self):
        return self._get_nested('continent', 'country', 'currency', 'symbol')

    @property
    def registered_country(self):
        return self._get_nested('registered_country', 'name')

    @property
    def registered_country_code(self):
        return self._get_nested('registered_country', 'code')

    @property
    def registered_country_geoname_id(self):
        return self._get_nested('registered_country', 'geoname_id')

    @property
    def asn(self):
        return self._get_nested('asn', 'number')

    @property
    def org(self):
        return self._get_nested('asn', 'name')


class Ip2geoQuery(MultipleResultsQuery):
    """
    IP2Geo Geocoder
    ===============

    API Reference
    -------------
    https://ip2geo.dev/docs

    An API key is required. Get one at https://ip2geo.dev.

    Parameters
    ----------
    :param location: IP address to geocode (or 'me' for current IP).
    :param key: IP2Geo API key (required).
    """
    provider = 'ip2geo'
    method = 'geocode'

    _URL = 'https://api.ip2geo.dev/convert'
    _RESULT_CLASS = Ip2geoResult
    _KEY_MANDATORY = True

    def _build_headers(self, provider_key, **kwargs):
        return {
            'X-Api-Key': provider_key,
        }

    def _build_params(self, location, provider_key, **kwargs):
        if location and location.lower() != 'me':
            return {'ip': location}
        return {}

    def _adapt_results(self, json_response):
        data = json_response.get('data')
        if data:
            return [data]
        return []

    def _catch_errors(self, json_response):
        if not json_response.get('success'):
            self.error = json_response.get('message', 'Unknown error')
            return self.error
        return None


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    g = Ip2geoQuery('8.8.8.8', key='<your-api-key>')
    g.debug()
