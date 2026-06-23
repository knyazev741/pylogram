#  Pylogram - Telegram MTProto API Client Library for Python
#  Copyright (C) 2017-2023 Dan <https://github.com/delivrance>
#  Copyright (C) 2023-2024 Pylakey <https://github.com/pylakey>
#
#  This file is part of Pylogram.
#
#  Pylogram is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  Pylogram is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with Pylogram.  If not, see <http://www.gnu.org/licenses/>.

import asyncio

from pylogram import enums, raw
from pylogram.types import MessageEntity


def test_write_does_not_leak_inherited_raw():
    # The base ``Object`` stores an internal ``_raw`` attribute on every
    # instance. ``MessageEntity.write()`` builds the raw TL entity from
    # ``self.__dict__`` and must drop ``_raw`` before constructing it,
    # otherwise copying/sending any message that carries entities raises:
    #
    #   TypeError: MessageEntityMention.__init__() got an unexpected
    #              keyword argument '_raw'
    entity = MessageEntity(type=enums.MessageEntityType.MENTION, offset=0, length=7)

    raw_entity = asyncio.run(entity.write())

    assert isinstance(raw_entity, raw.types.MessageEntityMention)
    assert raw_entity.offset == 0
    assert raw_entity.length == 7
