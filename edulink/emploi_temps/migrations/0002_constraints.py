from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('emploi_temps', '0001_initial')]
    operations = [
        migrations.AlterField(
            model_name='cours', name='jour',
            field=models.CharField(choices=[('lundi', 'Lundi'), ('mardi', 'Mardi'), ('mercredi', 'Mercredi'), ('jeudi', 'Jeudi'), ('vendredi', 'Vendredi'), ('samedi', 'Samedi')], max_length=20),
        ),
        migrations.AddConstraint(
            model_name='cours',
            constraint=models.CheckConstraint(condition=models.Q(('heure_fin__gt', models.F('heure_debut'))), name='cours_heure_fin_apres_debut'),
        ),
    ]
