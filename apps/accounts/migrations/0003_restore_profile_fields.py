
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_usedlogintoken_userdetail_last_login_and_more'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.AddField(
                    model_name='userdetail',
                    name='jinsi',
                    field=models.CharField(
                        max_length=100,
                        null=True,
                        blank=True
                    ),
                ),
                migrations.AddField(
                    model_name='userdetail',
                    name='maqsadi',
                    field=models.CharField(
                        max_length=100,
                        null=True,
                        blank=True
                    ),
                ),
            ],
            state_operations=[],
        ),
    ]
