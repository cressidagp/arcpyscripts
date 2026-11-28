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

FARMER_SALDEAN_TEXTS = [
"Now how am I supposed to get those mechanical wretches out of my fields?",
"A bunch of thugs and thieves aren't going to get me to leave my land!",
"They might have run all the other farmers off, but the Saldean's will never leave Westfall."
]

NPC_FARMER_SALDEAN = 233

FARMER_SALDEAN_STATE = {}

def FarmerSaldean_onAIUpdate( unit, event ):
    guid = unit.getGUID()

    if guid not in FARMER_SALDEAN_STATE:
        FARMER_SALDEAN_STATE[ guid ] = 0

    state = FARMER_SALDEAN_STATE[ guid ]

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, FARMER_SALDEAN_TEXTS[ state ] )

    if state == 2:
            state = 0
    else:
            state = state + 1
            
    FARMER_SALDEAN_STATE[ unit.getGUID() ] = state

    unit.ModifyAIUpdateEvent( (Math.randomUInt( 180 ) + 150) * 1000 )

def FarmerSaldean_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( Math.randomUInt( 15 ) * 1000 )

arcemu.RegisterUnitEvent( NPC_FARMER_SALDEAN, arcemu.CREATURE_EVENT_ON_LOAD, FarmerSaldean_onLoad )
arcemu.RegisterUnitEvent( NPC_FARMER_SALDEAN, arcemu.CREATURE_EVENT_ON_AIUPDATE, FarmerSaldean_onAIUpdate )