from django.db import migrations, models
from django.core.validators import MaxValueValidator, MinLengthValidator, MinValueValidator


class Migration(migrations.Migration):
    dependencies = [('notes', '0001_initial')]
    operations = [
        migrations.AlterField(
            model_name='matiere', name='code',
            field=models.CharField(max_length=10, unique=True, validators=[MinLengthValidator(2)]),
        ),
        migrations.AlterField(
            model_name='note', name='note',
            field=models.DecimalField(decimal_places=2, max_digits=4, validators=[MinValueValidator(0), MaxValueValidator(20)]),
        ),
    ]
