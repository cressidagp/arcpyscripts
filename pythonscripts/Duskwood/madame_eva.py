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

MADAME_EVA_TEXTS = [
"I sense evil brewing. . . .",
"The stars speak to me.  They whisper of the horrors waiting in the night.",
"The future holds much death and uncertainty, not unlike the past.",
"The spirits whisper in my ear.  They are restless and full of angst."
]

NPC_MADAME_EVA = 265

MADAME_EVA_STATE = {}

def MadameEva_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in MADAME_EVA_STATE:
        MADAME_EVA_STATE[ guid ] = 0

    state = MADAME_EVA_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, MADAME_EVA_TEXTS[ state ] )

    if state == 3:
            state = 0
    else:
            state = state + 1
            
    MADAME_EVA_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 30 ) + 150) * 1000 )

def MadameEva_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_MADAME_EVA, arcemu.CREATURE_EVENT_ON_LOAD, MadameEva_onLoad )
arcemu.RegisterUnitEvent( NPC_MADAME_EVA, arcemu.CREATURE_EVENT_ON_AIUPDATE, MadameEva_onAIUpdate )