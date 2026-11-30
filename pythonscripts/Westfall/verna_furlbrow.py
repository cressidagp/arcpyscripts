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

VERNA_FURLBROW_TEXTS = [
"Don't worry, Old Blanchy, we'll get you something to eat soon. . .",
"I never thought the day would come that I'd leave my homeland of Westfall. . . ."
]

NPC_VERNA_FURLBROW = 238

VERNA_FURLBROW_STATE = {}

def VernaFurlbrow_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in VERNA_FURLBROW_STATE:
        VERNA_FURLBROW_STATE[ guid ] = 0

    state = VERNA_FURLBROW_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, VERNA_FURLBROW_TEXTS[ state ] )

    if state == 1:
            state = 0
    else:
            state = state + 1
            
    VERNA_FURLBROW_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 180 ) + 150) * 1000 )

def VernaFurlbrow_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_VERNA_FURLBROW, arcemu.CREATURE_EVENT_ON_LOAD, VernaFurlbrow_onLoad )
arcemu.RegisterUnitEvent( NPC_VERNA_FURLBROW, arcemu.CREATURE_EVENT_ON_AIUPDATE, VernaFurlbrow_onAIUpdate )