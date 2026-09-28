from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('etudiants', '0001_initial')]
    operations = [
        migrations.AlterField(
            model_name='classe', name='nom',
            field=models.CharField(max_length=50, validators=[]),
        ),
        migrations.AddConstraint(
            model_name='classe',
            constraint=models.UniqueConstraint(fields=('nom', 'niveau'), name='unique_classe_nom_niveau'),
        ),
    ]
