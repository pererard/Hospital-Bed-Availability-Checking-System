# hospital/serializers.py
from rest_framework import serializers
from .models import Hospital, Bed

class HospitalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = '__all__'


class BedSerializer(serializers.ModelSerializer):
    # Show hospital details in responses
    hospital = HospitalSerializer(read_only=True)
    # Accept hospital name when creating/updating a bed
    hospital_name = serializers.CharField(write_only=True)

    class Meta:
        model = Bed
        fields = ['id', 'bed_number', 'is_available', 'hospital', 'hospital_name']

    def create(self, validated_data):
        # Pop hospital_name from the payload
        hospital_name = validated_data.pop("hospital_name")
        try:
            hospital = Hospital.objects.get(name=hospital_name)
        except Hospital.DoesNotExist:
            raise serializers.ValidationError({"hospital_name": "Hospital not found"})
        bed = Bed.objects.create(hospital=hospital, **validated_data)
        return bed

    def update(self, instance, validated_data):
        if "hospital_name" in validated_data:
            hospital_name = validated_data.pop("hospital_name")
            try:
                hospital = Hospital.objects.get(name=hospital_name)
                instance.hospital = hospital
            except Hospital.DoesNotExist:
                raise serializers.ValidationError({"hospital_name": "Hospital not found"})

        return super().update(instance, validated_data)
