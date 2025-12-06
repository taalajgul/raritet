from django.db import models

# Create your models here.
# книга ю категория жанр автор издательсвто
class Publisher(models.Model):
    name = models.CharField(max_length=150,verbose_name="Название издателя")
    founding_date = models.DateField(verbose_name="Дата основания")

    class Meta:
        verbose_name="Издатель"
        verbose_name_plural="Издатели"

    def __str__(self):
        return f"{self.name} {self.founding_date}"
    
class Author(models.Model):
    firstname = models.CharField(max_length=250,verbose_name="Имя")
    lastname = models.CharField(max_length=250,verbose_name="Фамилия")
    middle_name = models.CharField(max_length=250, null=True, blank=True,verbose_name="Второе имя")
    father_name = models.CharField(max_length=250, null=True, blank=True,verbose_name="Отчество")
    date_of_birth = models.DateField(verbose_name="Дата рождения")
    date_of_death = models.DateField(null=True, blank=True,verbose_name="Дата смерти")
    biography = models.TextField(max_length=400000,verbose_name="Биография")
    class Meta:
        verbose_name="Автор"
        verbose_name_plural="Авторы"


    def __str__(self):
        name = []
        names = [self.firstname, self.middle_name, self.lastname, self.father_name]

        for n in names:
            if n:
                name.append(n)

        result = f"{' '.join(name)} - ({self.date_of_birth})"
        if self.date_of_death:
            result += f" - ({self.date_of_death})"
        

        return result
    

class Genre(models.Model):
    name = models.CharField(max_length=150,verbose_name="Название жанра")   
    class Meta:
        verbose_name="Жанр"
        verbose_name_plural="Жанры"   

    def __str__(self):
        return self.name
    

class Category(models.Model):
    name = models.CharField(max_length=150,verbose_name="Название категории")   
    class Meta:
        verbose_name="Категория"
        verbose_name_plural="Категории"

    def __str__(self):
        return self.name
    

class Book(models.Model):
    COVER_TYPES =(
        ('soft', 'Мягкая обложка'),
        ('hard', 'Твердая обложка'),
    )
    
    name = models.CharField(max_length=255,verbose_name="Название книги")
    price = models.PositiveIntegerField(verbose_name="Цена")
    description = models.TextField(max_length=20000,verbose_name="Описание")
    cover_type = models.CharField(choices=COVER_TYPES,max_length=16,verbose_name="Тип обложки")
    release_date = models.DateField(verbose_name="Дата выпуска")
    page_count = models.PositiveIntegerField(verbose_name="Количество страниц")

    
    author = models.ManyToManyField(Author,verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.CASCADE,verbose_name="Категория")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE,verbose_name="Издатель")
    genre = models.ManyToManyField(Genre,verbose_name="Жанр")
    class Meta:
        verbose_name="Книга"
        verbose_name_plural="Книги"
    def __str__(self):
        return f"{self.name} ({self.release_date})"