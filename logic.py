import asyncio

import aiohttp
import random

class Pokemon:
    pokemons = {}

    def __init__(self, owner):
        self.owner = owner
        self.pokemon_number = random.randint(1, 1000)  # nomor random untuk ambil data dari PokeAPI
        self.name = None
        self.level = 1
        self.is_rare = False
        self.hp = random.randint(110, 120)
        self.power = random.randint(10, 30)
        pokemon_trainer = self.owner
        self.pokemon_trainer = pokemon_trainer
        if pokemon_trainer not in Pokemon.pokemons:
            Pokemon.pokemons[pokemon_trainer] = self
        else:
            self = Pokemon.pokemons[pokemon_trainer]

    async def get_name(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data['forms'][0]['name']
                else:
                    return "Pikachu"

    async def info(self):
        if not self.name:
            self.name = await self.get_name()
        return f"{self.owner} memiliki {self.name} Level {self.level}\nHP: {self.hp} Power: {self.power}"

    async def show_img(self):
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    return data['sprites']['front_default']
                else:
                    return None
                
    async def attack(self, enemy):
        if isinstance(enemy, Wizard):  # Periksa apakah musuh adalah tipe data Penyihir (instance dari kelas Penyihir)
            kesempatan = random.randint(1,5)
            if kesempatan == 1:
                return "Pokemon penyihir menggunakan perisai dalam pertarungan"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Pertarungan @{self.pokemon_trainer} dengan @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"@{self.pokemon_trainer} menang melawan @{enemy.pokemon_trainer}!"
        
class Wizard(Pokemon):
    async def attack(self, enemy):
        return await super().attack(enemy)
    
class Fighter(Pokemon):
    async def attack(self, enemy):
        kekuatan_super = random.randint(5,15)
        self.power += kekuatan_super
        hasil = await super().attack(enemy)
        self.power -= kekuatan_super
        return hasil + f"\nPetarung menggunakan serangan super dengan kekuatan:{kekuatan_super} "
    
async def main():
    wizard = Wizard("username1")
    fighter = Fighter("username2")
    print(await wizard.info())
    print()
    print(await fighter.info())
    print()
    print(await fighter.attack(wizard))

if __name__ == '__main__':
    asyncio.run(main())