# Merges the PrivDev fork's labeling migrations (0040 next_labeling, 0041 answer_goal)
# with upstream's 0040 (ranking question type). No schema operations of its own.

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("labeling", "0041_labeling_answer_goal"),
        ("labeling", "0040_alter_labelingelement_question_type"),
    ]

    operations = []
