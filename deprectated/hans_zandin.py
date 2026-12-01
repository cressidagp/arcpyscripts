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

HANS_ZANDIN_TEXTS = [
"I spent my whole life caring for these trees. Pruning and nurturing them... only fitting that they have joined me in death.",
"This orchard is now as barren and lifeless as my rotting shell. Once these trees bloomed with fruit but now there is only rot.",
"My trees.... they have withered up and died just like me."
]

NPC_HANS_ZANDIN = 2396

HANS_ZANDIN_STATE = {}

def HansZandin_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in HANS_ZANDIN_STATE:
        HANS_ZANDIN_STATE[ guid ] = 0

    state = HANS_ZANDIN_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_UNIVERSAL, HANS_ZANDIN_TEXTS[ state ] )

    if state == 2:
            state = 0
    else:
            state = state + 1
            
    HANS_ZANDIN_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 150 ) + 300) * 1000 )

def HansZandin_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( (Math.randomUInt( 30 ) + 30) * 1000 )

arcemu.RegisterUnitEvent( NPC_HANS_ZANDIN, arcemu.CREATURE_EVENT_ON_LOAD, HansZandin_onLoad )
arcemu.RegisterUnitEvent( NPC_HANS_ZANDIN, arcemu.CREATURE_EVENT_ON_AIUPDATE, HansZandin_onAIUpdate )