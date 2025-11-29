from django.db import models

# Create your models here.
class Author(models.Model):
  name = models.CharField(max_length=100)
  bio = models.TextField(blank=True, null=True) # The 'blank' attribute allows the field to be optional in forms, while 'null' allows it to be optional in the database.

  def __str__(self):  # This method returns a string representation of the model instance.
    return self.name
  

class Category(models.Model):
  name = models.CharField(max_length=100)

  def __str__(self):
    return self.name
  
class Book(models.Model):
  title = models.CharField(max_length = 200)
  published_year = models.IntegerField()
  author = models.ForeignKey(Author, on_delete=models.CASCADE) # The 'on_delete=models.CASCADE' argument specifies that if the referenced Author is deleted, all associated Book records should also be deleted.
  category = models.ForeignKey(Category, on_delete=models.CASCADE)
  is_available = models.BooleanField(default=True) 

  def __str__(self):
    return f"{self.author.name} published {self.title} in {self.published_year} in category {self.category.name}\n"
