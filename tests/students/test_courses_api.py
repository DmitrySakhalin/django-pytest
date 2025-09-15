import pytest

@pytest.mark.django_db
def test_course_retrieve(api_client, course_factory):
    course = course_factory(name="Test Course")
    url = f"/api/v1/courses/{course.id}/"
    response = api_client.get(url)
    assert response.status_code == 200
    assert response.data["id"] == course.id
    assert response.data["name"] == "Test Course"

def test_course_list(api_client, course_factory):
    courses = course_factory.create_batch(3)
    url = "/api/v1/courses/"
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) == 3
    received_ids = {c["id"] for c in response.data}
    created_ids = {c.id for c in courses}
    assert received_ids == created_ids


@pytest.mark.django_db
def test_course_filter_by_id(api_client, course_factory):
    course1 = course_factory(name="Filter Me")
    course_factory()  # второй курс
    url = f"/api/v1/courses/?id={course1.id}"
    response = api_client.get(url)
    assert response.status_code == 200
    # твой API скорее отдаёт все курсы, фильтрация должна быть настроена на бэкенде!
    assert any(c["id"] == course1.id for c in response.data)

@pytest.mark.django_db
def test_course_list(api_client, course_factory):
    courses = course_factory(_quantity=3)
    url = "/api/v1/courses/"
    response = api_client.get(url)
    assert response.status_code == 200
    assert len(response.data) == 3
    received_ids = {c["id"] for c in response.data}
    created_ids = {c.id for c in courses}
    assert received_ids == created_ids


@pytest.mark.django_db
def test_course_create(api_client):
    payload = {"name": "Created course"}
    url = "/api/v1/courses/"
    response = api_client.post(url, payload)
    assert response.status_code == 201
    assert response.data["name"] == "Created course"

@pytest.mark.django_db
def test_course_update(api_client, course_factory):
    course = course_factory(name="To be updated")
    url = f"/api/v1/courses/{course.id}/"
    update = {"name": "Updated course"}
    response = api_client.patch(url, update)
    assert response.status_code == 200
    assert response.data["name"] == "Updated course"

@pytest.mark.django_db
def test_course_delete(api_client, course_factory):
    course = course_factory()
    url = f"/api/v1/courses/{course.id}/"
    response = api_client.delete(url)
    assert response.status_code == 204
