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

YARLYN_AMBERSTILL_TEXTS = [
"Come back, Fluffy!",
"Why do you run from me, Fluffy?!",
"C'mon, Fluffy! I just want to give you a bath!",
"Fluffy! Fluffy, stop running!",
"Carrots every day for a year if you stop!",
"Don't make me get my pappy to catch you! He likes to catch bunnies using his rifle!"
]

NPC_YARLYN_AMBERSTILL = 1263

YARLYN_AMBERSTILL_STATE = {}

def YarlynAmberstill_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in YARLYN_AMBERSTILL_STATE:
        YARLYN_AMBERSTILL_STATE[ guid ] = 0

    state = YARLYN_AMBERSTILL_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, YARLYN_AMBERSTILL_TEXTS[ state ] )
    unit.emote( arcemu.EMOTE_ONESHOT_QUESTION )

    if state == 5:
            state = 0
    else:
            state = state + 1
            
    YARLYN_AMBERSTILL_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 15 ) + 30) * 1000 )

def YarlynAmberstill_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_YARLYN_AMBERSTILL, arcemu.CREATURE_EVENT_ON_LOAD, YarlynAmberstill_onLoad )
arcemu.RegisterUnitEvent( NPC_YARLYN_AMBERSTILL, arcemu.CREATURE_EVENT_ON_AIUPDATE, YarlynAmberstill_onAIUpdate )