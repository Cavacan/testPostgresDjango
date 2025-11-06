from django.db import models

# Create your models here.
class OperationalData(models.Model):
    # Djangoは自動的にIDフィールドを作成しますが、
    # 既存テーブルに対応させる場合は primary_key=True を使うこともあります。
    entry_date = models.DateField()
    person_name = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    value = models.IntegerField()
    
    class Meta:
        # 既存のテーブル名を指定 (Djangoの命名規則を上書き)
        db_table = 'operational_data'
        
    def __str__(self):
        return f'{self.entry_date} - {self.person_name}'