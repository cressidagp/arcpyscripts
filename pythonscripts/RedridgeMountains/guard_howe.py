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

GUARD_HOWE_TEXTS = [
"Marshal Marris expects the reserve from Stormwind any time now. . . ."
]

NPC_GUARD_HOWE = 903

def GuardHowe_onAIUpdate( unit, event ):

    unit.sendChatMessage( arcemu.CHAT_MSG_MONSTER_SAY, arcemu.LANG_COMMON, GUARD_HOWE_TEXTS[ 0 ] )
    unit.emote( arcemu.EMOTE_ONESHOT_TALK )

    unit.ModifyAIUpdateEvent( 180 * 1000 )

def GuardHowe_onLoad( unit, event ):

    unit.RegisterAIUpdateEvent( 25 * 1000 )

arcemu.RegisterUnitEvent( NPC_GUARD_HOWE, arcemu.CREATURE_EVENT_ON_LOAD, GuardHowe_onLoad )
arcemu.RegisterUnitEvent( NPC_GUARD_HOWE, arcemu.CREATURE_EVENT_ON_AIUPDATE, GuardHowe_onAIUpdate )