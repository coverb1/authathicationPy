from django.contrib.auth.models import User
from rest_framework  import serializers

class userSerializer(serializers.ModelSerializer):
    class meta:
        model=User
        fields=["id","userName","password"]
        extra_kwarg={"password":{"write_only":True}}

        def create(self,validated_data):
            user=User.objects.create_user(**validated_data)
            return user
