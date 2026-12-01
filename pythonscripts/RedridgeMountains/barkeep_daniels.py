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

BARKEEP_DANIELS_TEXTS = [
"Pull up a stool and have a drink!",
"The bottles are dusty but the liquor goes down clean!"
]

NPC_BARKEEP_DANIELS = 346

BARKEEP_DANIELS_STATE = {}

def BarkeepDaniels_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in BARKEEP_DANIELS_STATE:
        BARKEEP_DANIELS_STATE[ guid ] = 0

    state = BARKEEP_DANIELS_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, BARKEEP_DANIELS_TEXTS[ state ] )

    if state == 1:
            state = 0
    else:
            state = state + 1
            
    BARKEEP_DANIELS_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 30 ) + 150) * 1000 )

def BarkeepDaniels_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_BARKEEP_DANIELS, arcemu.CREATURE_EVENT_ON_LOAD, BarkeepDaniels_onLoad )
arcemu.RegisterUnitEvent( NPC_BARKEEP_DANIELS, arcemu.CREATURE_EVENT_ON_AIUPDATE, BarkeepDaniels_onAIUpdate )