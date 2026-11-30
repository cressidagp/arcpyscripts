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

GUARD_HIETT_TEXTS = [
"Hopefully the reinforcements from Stormwind show up soon. . . ."
]

NPC_GUARD_HIETT = 933

def GuardHiett_onAIUpdate( unit, event ):

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, GUARD_HIETT_TEXTS[ 0 ] )
    unit.emote( arcemu.EMOTE_ONESHOT_TALK )

    unit.ModifyAIUpdateEvent( 180 * 1000 )

def GuardHiett_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( 105 * 1000 )

arcemu.RegisterUnitEvent( NPC_GUARD_HIETT, arcemu.CREATURE_EVENT_ON_LOAD, GuardHiett_onLoad )
arcemu.RegisterUnitEvent( NPC_GUARD_HIETT, arcemu.CREATURE_EVENT_ON_AIUPDATE, GuardHiett_onAIUpdate )