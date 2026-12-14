# Equipos nuevos de líderes, jefes, Alto Mando y Campeón.
# Se conservan niveles, número de Pokémon e IVs del original (por posición).
# Formato de cada Pokémon: (especie, nivel, habilidad, naturaleza, objeto, [movs], extra)
#   extra: dict opcional, p. ej. {'Tera Type': 'Dragon'}
# AI: None = se deja la del original.
SMART = 'Smart Trainer'
TEAMS = {
 'TRAINER_ROXANNE_1': (None, [
  ('Roggenrola', 12, 'Sturdy', 'Adamant', None, ['Rock Tomb', 'Headbutt', 'Harden', 'Sand Attack']),
  ('Geodude', 12, 'Sturdy', 'Adamant', None, ['Rock Tomb', 'Tackle', 'Defense Curl', 'Rollout']),
  ('Nosepass', 15, 'Sturdy', 'Careful', 'Oran Berry', ['Rock Tomb', 'Thunder Wave', 'Shock Wave', 'Harden']),
 ]),
 'TRAINER_BRAWLY_1': (None, [
  ('Machop', 16, 'Guts', 'Adamant', None, ['Karate Chop', 'Low Kick', 'Leer', 'Bulk Up']),
  ('Timburr', 16, 'Guts', 'Adamant', None, ['Low Kick', 'Rock Throw', 'Leer', 'Bulk Up']),
  ('Makuhita', 19, 'Thick Fat', 'Adamant', 'Sitrus Berry', ['Arm Thrust', 'Fake Out', 'Vital Throw', 'Bulk Up']),
 ]),
 'TRAINER_WATTSON_1': (None, [
  ('Voltorb', 20, 'Soundproof', 'Timid', None, ['Spark', 'Charge Beam', 'Rollout', 'Self-Destruct']),
  ('Helioptile', 20, 'Dry Skin', 'Timid', None, ['Parabolic Charge', 'Mud-Slap', 'Quick Attack', 'Thunder Wave']),
  ('Magneton', 22, 'Sturdy', 'Modest', None, ['Spark', 'Mirror Shot', 'Thunder Wave', 'Supersonic']),
  ('Manectric', 24, 'Static', 'Timid', 'Sitrus Berry', ['Spark', 'Bite', 'Quick Attack', 'Thunder Wave']),
 ]),
 'TRAINER_FLANNERY_1': (None, [
  ('Litleo', 24, 'Unnerve', 'Modest', None, ['Fire Fang', 'Headbutt', 'Work Up', 'Noble Roar']),
  ('Slugma', 24, 'Flame Body', 'Bold', None, ['Incinerate', 'Rock Throw', 'Yawn', 'Smog']),
  ('Camerupt', 26, 'Solid Rock', 'Quiet', None, ['Incinerate', 'Bulldoze', 'Rock Slide', 'Yawn']),
  ('Torkoal', 29, 'Drought', 'Quiet', 'White Herb', ['Overheat', 'Body Slam', 'Rock Slide', 'Yawn']),
 ]),
 'TRAINER_NORMAN_1': (SMART, [
  ('Spinda', 27, 'Own Tempo', 'Jolly', None, ['Fake Out', 'Teeter Dance', 'Psybeam', 'Facade']),
  ('Vigoroth', 27, 'Vital Spirit', 'Jolly', None, ['Slash', 'Encore', 'Bulk Up', 'Rock Tomb']),
  ('Linoone', 29, 'Gluttony', 'Adamant', 'Sitrus Berry', ['Belly Drum', 'Slash', 'Quick Attack', 'Rock Smash']),
  ('Slaking', 31, 'Truant', 'Adamant', 'Normalium Z', ['Facade', 'Slack Off', 'Yawn', 'Feint Attack']),
 ]),
 'TRAINER_WINONA_1': (SMART, [
  ('Corvisquire', 29, 'Big Pecks', 'Jolly', None, ['Pluck', 'Taunt', 'Scary Face', 'Rock Tomb']),
  ('Tropius', 29, 'Chlorophyll', 'Modest', None, ['Air Slash', 'Razor Leaf', 'Sunny Day', 'Synthesis']),
  ('Pelipper', 30, 'Drizzle', 'Modest', None, ['Water Pulse', 'Air Cutter', 'Supersonic', 'Protect']),
  ('Skarmory', 31, 'Sturdy', 'Impish', None, ['Steel Wing', 'Aerial Ace', 'Spikes', 'Agility']),
  ('Altaria', 33, 'Natural Cure', 'Adamant', 'Altarianite', ['Dragon Dance', 'Take Down', 'Dragon Breath', 'Roost']),
 ]),
 'TRAINER_TATE_AND_LIZA_1': (SMART, [
  ('Gallade', 41, 'Sharpness', 'Adamant', 'Life Orb', ['Psycho Cut', 'Leaf Blade', 'Night Slash', 'Protect']),
  ('Gardevoir', 41, 'Trace', 'Modest', 'Gardevoirite', ['Dazzling Gleam', 'Psychic', 'Thunderbolt', 'Protect']),
  ('Lunatone', 42, 'Levitate', 'Quiet', 'Sitrus Berry', ['Trick Room', 'Psychic', 'Moonblast', 'Ice Beam']),
  ('Solrock', 42, 'Levitate', 'Brave', 'Sitrus Berry', ['Rock Slide', 'Zen Headbutt', 'Will-O-Wisp', 'Explosion']),
 ]),
 'TRAINER_JUAN_1': (SMART, [
  ('Lanturn', 41, 'Volt Absorb', 'Modest', None, ['Scald', 'Discharge', 'Ice Beam', 'Confuse Ray']),
  ('Whiscash', 41, 'Oblivious', 'Adamant', None, ['Earthquake', 'Waterfall', 'Dragon Dance', 'Rest']),
  ('Toxapex', 43, 'Regenerator', 'Bold', 'Black Sludge', ['Scald', 'Toxic', 'Recover', 'Baneful Bunker']),
  ('Crawdaunt', 43, 'Adaptability', 'Adamant', 'Life Orb', ['Crabhammer', 'Crunch', 'Aqua Jet', 'Swords Dance']),
  ('Kingdra', 46, 'Swift Swim', 'Modest', 'Mystic Water', ['Surf', 'Dragon Pulse', 'Ice Beam', 'Rain Dance'], {'Tera Type': 'Dragon'}),
 ]),
 'TRAINER_MAXIE_MT_CHIMNEY': (None, [
  ('Houndour', 24, 'Flash Fire', 'Timid', None, ['Fire Fang', 'Bite', 'Howl', 'Roar']),
  ('Golbat', 24, 'Inner Focus', 'Jolly', None, ['Bite', 'Wing Attack', 'Poison Fang', 'Confuse Ray']),
  ('Camerupt', 25, 'Solid Rock', 'Quiet', 'Sitrus Berry', ['Incinerate', 'Bulldoze', 'Rock Slide', 'Yawn']),
 ]),
 'TRAINER_MAXIE_MAGMA_HIDEOUT': (SMART, [
  ('Houndoom', 37, 'Flash Fire', 'Timid', None, ['Flamethrower', 'Dark Pulse', 'Will-O-Wisp', 'Nasty Plot']),
  ('Crobat', 38, 'Infiltrator', 'Jolly', None, ['Cross Poison', 'Brave Bird', 'U-turn', 'Roost']),
  ('Camerupt', 39, 'Solid Rock', 'Modest', 'Cameruptite', ['Earth Power', 'Flamethrower', 'Rock Slide', 'Yawn']),
 ]),
 'TRAINER_MAXIE_MOSSDEEP': (SMART, [
  ('Houndoom', 42, 'Flash Fire', 'Timid', 'Life Orb', ['Flamethrower', 'Dark Pulse', 'Sludge Bomb', 'Nasty Plot']),
  ('Crobat', 43, 'Infiltrator', 'Jolly', None, ['Cross Poison', 'Brave Bird', 'U-turn', 'Roost']),
  ('Camerupt', 44, 'Solid Rock', 'Modest', 'Cameruptite', ['Earth Power', 'Fire Blast', 'Rock Slide', 'Yawn']),
 ]),
 'TRAINER_ARCHIE': (SMART, [
  ('Tentacruel', 41, 'Clear Body', 'Calm', None, ['Scald', 'Sludge Bomb', 'Toxic Spikes', 'Rapid Spin']),
  ('Crobat', 41, 'Infiltrator', 'Jolly', None, ['Cross Poison', 'Brave Bird', 'U-turn', 'Roost']),
  ('Sharpedo', 43, 'Speed Boost', 'Adamant', 'Sharpedonite', ['Crunch', 'Waterfall', 'Psychic Fangs', 'Protect']),
 ]),
 'TRAINER_SIDNEY': (SMART, [
  ('Krookodile', 46, 'Intimidate', 'Jolly', 'Choice Scarf', ['Earthquake', 'Knock Off', 'Stone Edge', 'Close Combat']),
  ('Kingambit', 48, 'Supreme Overlord', 'Adamant', 'Black Glasses', ['Kowtow Cleave', 'Iron Head', 'Sucker Punch', 'Swords Dance']),
  ('Weavile', 46, 'Pressure', 'Jolly', 'Focus Sash', ['Triple Axel', 'Knock Off', 'Ice Shard', 'Low Kick']),
  ('Hydreigon', 48, 'Levitate', 'Modest', 'Expert Belt', ['Dark Pulse', 'Draco Meteor', 'Flamethrower', 'Flash Cannon']),
  ('Absol', 49, 'Super Luck', 'Jolly', 'Absolite', ['Knock Off', 'Sucker Punch', 'Play Rough', 'Swords Dance']),
 ]),
 'TRAINER_PHOEBE': (SMART, [
  ('Dusknoir', 48, 'Pressure', 'Relaxed', 'Leftovers', ['Shadow Sneak', 'Earthquake', 'Will-O-Wisp', 'Pain Split']),
  ('Gengar', 49, 'Cursed Body', 'Timid', 'Life Orb', ['Shadow Ball', 'Sludge Bomb', 'Focus Blast', 'Nasty Plot']),
  ('Sableye', 50, 'Prankster', 'Careful', 'Leftovers', ['Knock Off', 'Will-O-Wisp', 'Recover', 'Foul Play']),
  ('Mimikyu', 49, 'Disguise', 'Jolly', 'Life Orb', ['Play Rough', 'Shadow Claw', 'Shadow Sneak', 'Swords Dance']),
  ('Banette', 51, 'Insomnia', 'Adamant', 'Banettite', ['Shadow Claw', 'Knock Off', 'Will-O-Wisp', 'Destiny Bond']),
 ]),
 'TRAINER_GLACIA': (SMART, [
  ('Abomasnow', 50, 'Snow Warning', 'Brave', 'Light Clay', ['Aurora Veil', 'Blizzard', 'Wood Hammer', 'Ice Shard']),
  ('Froslass', 50, 'Cursed Body', 'Timid', 'Focus Sash', ['Ice Beam', 'Shadow Ball', 'Spikes', 'Destiny Bond']),
  ('Baxcalibur', 52, 'Thermal Exchange', 'Adamant', 'Lum Berry', ['Glaive Rush', 'Icicle Crash', 'Earthquake', 'Dragon Dance']),
  ('Lapras', 52, 'Water Absorb', 'Modest', 'Leftovers', ['Freeze-Dry', 'Surf', 'Thunderbolt', 'Sing']),
  ('Glalie', 53, 'Inner Focus', 'Jolly', 'Glalitite', ['Double-Edge', 'Earthquake', 'Ice Shard', 'Explosion']),
 ]),
 'TRAINER_DRAKE': (SMART, [
  ('Garchomp', 52, 'Rough Skin', 'Jolly', 'Rocky Helmet', ['Earthquake', 'Dragon Claw', 'Stone Edge', 'Stealth Rock']),
  ('Dragonite', 54, 'Multiscale', 'Adamant', 'Lum Berry', ['Dragon Dance', 'Extreme Speed', 'Fire Punch', 'Earthquake']),
  ('Kingdra', 53, 'Swift Swim', 'Modest', 'Life Orb', ['Draco Meteor', 'Surf', 'Ice Beam', 'Rain Dance']),
  ('Flygon', 53, 'Levitate', 'Jolly', 'Choice Band', ['Earthquake', 'Outrage', 'U-turn', 'Stone Edge']),
  ('Salamence', 55, 'Intimidate', 'Adamant', 'Salamencite', ['Double-Edge', 'Earthquake', 'Dragon Dance', 'Roost']),
 ]),
 # Campeón de Hoenn: MÁXIMO (sustituye a Plubio en la Sala del Campeón)
 'TRAINER_WALLACE': (SMART, [
  ('Skarmory', 57, 'Sturdy', 'Impish', 'Rocky Helmet', ['Brave Bird', 'Spikes', 'Roost', 'Whirlwind']),
  ('Cradily', 55, 'Storm Drain', 'Careful', 'Leftovers', ['Giga Drain', 'Rock Slide', 'Recover', 'Stealth Rock']),
  ('Armaldo', 56, 'Battle Armor', 'Adamant', 'Sitrus Berry', ['Stone Edge', 'X-Scissor', 'Rapid Spin', 'Swords Dance']),
  ('Excadrill', 56, 'Mold Breaker', 'Jolly', 'Life Orb', ['Earthquake', 'Iron Head', 'Rock Slide', 'Swords Dance'], {'Tera Type': 'Ground'}),
  ('Aggron', 56, 'Rock Head', 'Adamant', 'Choice Band', ['Head Smash', 'Heavy Slam', 'Earthquake', 'Ice Punch']),
  ('Metagross', 58, 'Clear Body', 'Jolly', 'Metagrossite', ['Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch']),
 ], {'Name': 'MÁXIMO', 'Pic': 'Steven'}),
 'TRAINER_STEVEN': (SMART, [
  ('Corviknight', 77, 'Pressure', 'Impish', 'Leftovers', ['Brave Bird', 'Body Press', 'Roost', 'U-turn']),
  ('Excadrill', 75, 'Sand Rush', 'Jolly', 'Life Orb', ['Earthquake', 'Iron Head', 'Rock Slide', 'Swords Dance']),
  ('Aggron', 76, 'Rock Head', 'Adamant', 'Choice Band', ['Head Smash', 'Heavy Slam', 'Earthquake', 'Ice Punch']),
  ('Cradily', 76, 'Storm Drain', 'Careful', 'Leftovers', ['Giga Drain', 'Rock Slide', 'Recover', 'Stealth Rock']),
  ('Armaldo', 76, 'Battle Armor', 'Adamant', 'Sitrus Berry', ['Stone Edge', 'X-Scissor', 'Rapid Spin', 'Swords Dance']),
  ('Metagross', 78, 'Clear Body', 'Adamant', 'Metagrossite', ['Meteor Mash', 'Zen Headbutt', 'Earthquake', 'Bullet Punch']),
 ]),
}
