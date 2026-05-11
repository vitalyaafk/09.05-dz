import sys
import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
django.setup()
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name

class Game(models.Model):
    title = models.CharField(max_length=255)
    release_year = models.PositiveIntegerField()
    genres = models.ManyToManyField(Genre, related_name="games")
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    def __str__(self):
        return f"{self.title} ({self.release_year})"
action = Genre.objects.create(name="Action")
rpg = Genre.objects.create(name="RPG")
strategy = Genre.objects.create(name="Strategy")
adventure = Genre.objects.create(name="Adventure")
witcher = Game.objects.create(
    title="The Witcher 3: Wild Hunt",
    release_year=2015,
    rating=10)
witcher.genres.add(action, rpg)
elden_ring = Game.objects.create(
    title="Elden Ring",
    release_year=2022,
    rating=9)
elden_ring.genres.add(action, rpg)
civ = Game.objects.create(
    title="Sid Meier's Civilization VI",
    release_year=2016,
    rating=8)
civ.genres.add(strategy)