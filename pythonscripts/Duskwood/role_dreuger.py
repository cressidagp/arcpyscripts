#
# ArcPyScripts for ArcEmu
# 2023-2026
# 
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# any later version.
# 
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
# 
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
# 
# 

import arcemu
import ArcPyMath as Math
from arcemu import Unit

ROLE_DREUGER_TEXTS = [
"The Council of Duskwood must take action.  Evil lingers in the air.",
"The people of Darkshire expect more from the Council.  We cannot let them suffer from this unholy wrath which plagues us.",
"Constant bickering will get us nowhere.  We need to take action."
]

NPC_ROLE_DREUGER = 269

ROLE_DREUGER_STATE = {}

def RoleDreuger_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in ROLE_DREUGER_STATE:
        ROLE_DREUGER_STATE[ guid ] = 0

    state = ROLE_DREUGER_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, ROLE_DREUGER_TEXTS[ state ] )

    if state == 2:
            state = 0
    else:
            state = state + 1
            
    ROLE_DREUGER_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( 120 * 1000 )

def RoleDreuger_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( (Math.randomUInt( 10 ) + 80) * 1000 )

arcemu.RegisterUnitEvent( NPC_ROLE_DREUGER, arcemu.CREATURE_EVENT_ON_LOAD, RoleDreuger_onLoad )
arcemu.RegisterUnitEvent( NPC_ROLE_DREUGER, arcemu.CREATURE_EVENT_ON_AIUPDATE, RoleDreuger_onAIUpdate )