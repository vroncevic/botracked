# -*- coding: UTF-8 -*-

'''
Module
    validator.py
Copyright
    Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    botracked is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    botracked is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Validator for the BotrackedBundle instance.
'''

from __future__ import annotations

from ats_utilities.base.setup.bundle import BaseBundle
from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

from botracked.core.service.bundle.runtime import BotRuntimeBundle
from botracked.infrastructure.cli.icli import ICLI
from botracked.infrastructure.gui.igui import IGUI
from botracked.setup.bundle import BotrackedBundle

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/botracked/blob/dev/LICENSE'
__version__ = '1.0.4'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'

class BotrackedBundleValidator:
    '''
        Validator for the BotrackedBundle instance.

        It defines:

            :methods:
                | validate - Validates the botracked bundle instance.
                | is_valid - Checks if bundle is valid.
    '''

    @classmethod
    def validate(cls, bundle: BotrackedBundle) -> None:
        '''
            Validates the botracked bundle instance.

            :param bundle: The bundle to validate.
            :exceptions:
                | ATSValueError: If bundle or required attributes are missing.
                | ATSTypeError: If bundle or attributes have invalid types.
        '''
        ctx: str = 'botracked_bundle_validator::validate(...)'
        not_none(bundle, ctx, 'the botracked bundle must be provided')
        istype(
            bundle,
            BotrackedBundle,
            ctx,
            'the botracked bundle must be an instance of BotrackedBundle',
        )

        not_none(bundle.base, ctx, 'the base bundle must be provided')
        not_none(bundle.service, ctx, 'the service must be provided')
        not_none(bundle.gui, ctx, 'the gui must be provided')
        not_none(bundle.cli, ctx, 'the cli must be provided')

        istype(
            bundle.base,
            BaseBundle,
            ctx,
            'the base bundle must be an instance of BaseBundle',
        )
        istype(
            bundle.service,
            BotRuntimeBundle,
            ctx,
            'the service must be an instance of BotRuntimeBundle',
        )
        istype(bundle.gui, IGUI, ctx, 'the gui must be an instance of IGUI')
        istype(bundle.cli, ICLI, ctx, 'the cli must be an instance of ICLI')

    @classmethod
    def is_valid(cls, bundle: BotrackedBundle) -> bool:
        '''
            Checks if bundle is valid without throwing exceptions.

            :param bundle: The bundle to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(bundle)
            return True
        except (ATSValueError, ATSTypeError):
            return False
