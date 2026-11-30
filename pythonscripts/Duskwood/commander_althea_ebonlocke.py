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

ALTHEA_EBONLOCKE_TEXTS = [
"Stay on the roads.  The forest is overrun with undead.",
"Fear not.  The Night Watch will rid the land of this foul taint soon enough."
]

NPC_ALTHEA_EBONLOCKE = 264

ALTHEA_EBONLOCKE_STATE = {}

def AltheaEbonlocke_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in ALTHEA_EBONLOCKE_STATE:
        ALTHEA_EBONLOCKE_STATE[ guid ] = 0

    state = ALTHEA_EBONLOCKE_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, ALTHEA_EBONLOCKE_TEXTS[ state ] )

    if state == 1:
            state = 0
    else:
            state = state + 1
            
    ALTHEA_EBONLOCKE_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 30 ) + 150) * 1000 )

def AltheaEbonlocke_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_ALTHEA_EBONLOCKE, arcemu.CREATURE_EVENT_ON_LOAD, AltheaEbonlocke_onLoad )
arcemu.RegisterUnitEvent( NPC_ALTHEA_EBONLOCKE, arcemu.CREATURE_EVENT_ON_AIUPDATE, AltheaEbonlocke_onAIUpdate )