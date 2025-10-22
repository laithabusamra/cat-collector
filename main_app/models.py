from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

# Create your models here.
MEALS = (
    ('B', 'Breakfast'),
    ('L', 'Lunch'),
    ('D', 'Dinner')
)

class Toy(models.Model):
  name = models.CharField(max_length=50)
  color = models.CharField(max_length=20)

  def __str__(self):
    return self.name

  def get_absolute_url(self):
      return reverse("toy-detail", kwargs={"pk": self.id})
    


class Cat(models.Model):
    name = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    age = models.IntegerField()
    #let's add manytomany a.k.a m2m/m:m relationship
    toys = models.ManyToManyField(Toy) 
    # add a foregin key linking to a user account/record 
    user = models.ForeignKey(User, on_delete=models.CASCADE)

# A good practice to use this magic model 
    def __str__(self):
        return self.name
    
    # a method to get the URL for this particular cat istance
    def get_absolute_url(self):
        #Use the reverse function to dynamically find the URL for viewing this cat's datails
        return reverse("cat-detail", kwargs={"cat_id": self.id})


class Feeding(models.Model):
    date = models.DateField('Feeding Date:')
    meal = models.CharField(
        max_length=1,
        choices= MEALS,
        default=MEALS[0][0]
        )
    #Creat a cat_id column for each feeding in the database

    cat = models.ForeignKey(Cat, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.get_meal_display()} on {self.date}"  
    
    # define the defult ordere of feedings
    class Meta:
        ordering = ['-date']


