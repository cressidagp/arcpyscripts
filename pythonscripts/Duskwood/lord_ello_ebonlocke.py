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

ELLO_EBONLOCKE_TEXTS = [
"Undead are crawling all over the land.  Where is the Stormwind Army?",
"The Night Watch alone cannot protect us forever.  We need the backing of the Stormwind Army."
]

NPC_ELLO_EBONLOCKE = 263

ELLO_EBONLOCKE_STATE = {}

def ElloEbonlocke_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in ELLO_EBONLOCKE_STATE:
        ELLO_EBONLOCKE_STATE[ guid ] = 0

    state = ELLO_EBONLOCKE_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, ELLO_EBONLOCKE_TEXTS[ state ] )

    if state == 1:
            state = 0
    else:
            state = state + 1
            
    ELLO_EBONLOCKE_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( 120 * 1000 )

def ElloEbonlocke_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 30 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_ELLO_EBONLOCKE, arcemu.CREATURE_EVENT_ON_LOAD, ElloEbonlocke_onLoad )
arcemu.RegisterUnitEvent( NPC_ELLO_EBONLOCKE, arcemu.CREATURE_EVENT_ON_AIUPDATE, ElloEbonlocke_onAIUpdate )