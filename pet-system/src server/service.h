#ifndef __INC_SERVICE_H__
#define __INC_SERVICE_H__

// Offline Shop
#define WJ_OFFLINE_SHOP_SYSTEM
#ifdef WJ_OFFLINE_SHOP_SYSTEM
	#define SHOP_ITEM_MAX_PRICE 999999999
	#define SHOP_ITEM_MAX_CHEQUE 99
	#define OFFLINE_SHOP_TIME_LIMIT 3600 * 24
	#define OFFLINE_SHOP_RENEW_PRICE 1000000
#endif

// Character
#define EXTENDED_MOV_SPEED // 230 max vel mov --> change in char.cpp
#define EXTENDED_ATT_SPEED // 190 max vel att --> change in char.cpp
#define FASTER_BASE_MOV_SPEED // 130 base vel att --> change in char.cpp
#define SLOW_BONUS_EFFECTIVE
#define __SKILL_MUYEONG_DAMAGE_WHILE_RIDING__
#define ENABLE_IGNORE_LOWER_BUFFS
#define ENABLE_COMBO_ALWAYS_ENABLED
#define ENABLE_ANTI_EXP
#define ENABLE_ALIGNMENT_BONUS

// Game
#define ENABLE_GLOBAL_CHAT
#define ENABLE_HYPERLINK_MSG
#define BL_OFFLINE_MESSAGE
#define NORMAL_HORSE_DAMAGE
#define __WEAPON_COSTUME_SYSTEM__
#define __MOB_DISAPPEAR_FAST__
#define __MOB_DISAPPEAR_FAST__VALUE 2 // Replaces the value 2 to change time seconds for mob to disappear.
#define ENABLE_AFFECT_POLYMORPH_REMOVE
#define ENABLE_AFFECT_BUFF_REMOVE
#define ENABLE_BLACKSMITH_GOOD
#define __QUEST_RENEWAL__
#define ENABLE_AGGREGATE_MONSTER_EFFECT
//#define RANDOM_POINTS_M1
#define ENABLE_ATLAS_BOSS
#define __SWAP_ITEM_SYSTEM__

#define ENABLE_AUTODETECT_INTERNAL_IP
#define ENABLE_PROXY_IP
#define ENABLE_PORT_SECURITY
#define _IMPROVED_PACKET_ENCRYPTION_ // 패킷 암호화 개선
//#define __AUCTION__
#define __PET_SYSTEM__
#define __UDP_BLOCK__
#endif
