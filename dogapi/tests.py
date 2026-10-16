from rest_framework import status
from rest_framework.test import APITestCase

from .models import Breed, Dog


class DogApiTests(APITestCase):
    def setUp(self):
        self.breed = Breed.objects.create(
            name="Labrador",
            size="Large",
            friendliness=5,
            trainability=4,
            sheddingamount=3,
            exerciseneeds=5,
        )

    def test_create_list_retrieve_update_and_delete_dog(self):
        dog_data = {
            "name": "Milo",
            "age": 3,
            "breed": self.breed.pk,
            "gender": "Male",
            "color": "Black",
            "favoritefood": "Chicken",
            "favoritetoy": "Ball",
        }

        create_response = self.client.post(
            "/api/dogs",
            dog_data,
            format="json",
        )
        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        dog_id = create_response.data["id"]

        list_response = self.client.get("/api/dogs/")
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_response.data), 1)

        retrieve_response = self.client.get(f"/api/dogs/{dog_id}")
        self.assertEqual(retrieve_response.status_code, status.HTTP_200_OK)
        self.assertEqual(retrieve_response.data["name"], "Milo")

        dog_data["age"] = 4
        update_response = self.client.put(
            f"/api/dogs/{dog_id}/",
            dog_data,
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data["age"], 4)

        delete_response = self.client.delete(f"/api/dogs/{dog_id}/")
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Dog.objects.filter(pk=dog_id).exists())

    def test_create_and_validate_breed(self):
        breed_data = {
            "name": "Beagle",
            "size": "Medium",
            "friendliness": 4,
            "trainability": 3,
            "sheddingamount": 2,
            "exerciseneeds": 4,
        }
        response = self.client.post(
            "/api/breeds/",
            breed_data,
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        breed_id = response.data["id"]

        list_response = self.client.get("/api/breeds")
        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_response.data), 2)

        detail_response = self.client.get(f"/api/breeds/{breed_id}/")
        self.assertEqual(detail_response.status_code, status.HTTP_200_OK)
        self.assertEqual(detail_response.data["name"], "Beagle")

        breed_data["name"] = "Updated Beagle"
        update_response = self.client.put(
            f"/api/breeds/{breed_id}",
            breed_data,
            format="json",
        )
        self.assertEqual(update_response.status_code, status.HTTP_200_OK)
        self.assertEqual(update_response.data["name"], "Updated Beagle")

        delete_response = self.client.delete(f"/api/breeds/{breed_id}")
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Breed.objects.filter(pk=breed_id).exists())

        breed_data["friendliness"] = 6
        invalid_response = self.client.post(
            "/api/breeds/",
            breed_data,
            format="json",
        )
        self.assertEqual(
            invalid_response.status_code,
            status.HTTP_400_BAD_REQUEST,
        )

    def test_detail_endpoints_return_not_found_for_missing_records(self):
        dog_response = self.client.get("/api/dogs/9999/")
        breed_response = self.client.get("/api/breeds/9999/")

        self.assertEqual(dog_response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(breed_response.status_code, status.HTTP_404_NOT_FOUND)
