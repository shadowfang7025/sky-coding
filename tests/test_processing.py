import pytest

from src.processing import filter_by_state, sort_by_date

# Тесты функции, фильтрующей операции по статусу
raw_operations_list = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
]

executed_operations_list = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
]

cancelled_operations_list = [
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
]


@pytest.mark.parametrize(
    "full_list_of_operations, state, filtered_list_of_operations",
    [
        (raw_operations_list, "EXECUTED", executed_operations_list),
        (raw_operations_list, "CANCELED", cancelled_operations_list),
    ],
)
def test_filter_by_state(
    full_list_of_operations: list[dict], state: str, filtered_list_of_operations: list[dict]
) -> None:
    assert filter_by_state(full_list_of_operations, state) == filtered_list_of_operations


def test_filter_by_state_no_such_state() -> None:
    assert filter_by_state(executed_operations_list, "CANCELED") == []


# Тесты функции, фильтрующей операции по дате
reverse_sorted_operations_list = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
]

forward_sorted_operations_list = [
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58.425572"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25.241689"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33.419441"},
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29.512364"},
]


@pytest.mark.parametrize(
    "full_list_of_operations, reverse_by_date, sorted_list_of_operations",
    [
        (raw_operations_list, True, reverse_sorted_operations_list),
        (raw_operations_list, False, forward_sorted_operations_list),
    ],
)
def test_sort_by_date(
    full_list_of_operations: list[dict], reverse_by_date: bool, sorted_list_of_operations: list[dict]
) -> None:
    assert sort_by_date(full_list_of_operations, reverse_by_date) == sorted_list_of_operations


one_date_operations_list = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T04:00:29.512364"},
    {"id": 615064591, "state": "CANCELED", "date": "2019-07-03T10:00:33.419441"},
]

one_date_operations_list_reversive_sorted = [
    {"id": 615064591, "state": "CANCELED", "date": "2019-07-03T10:00:33.419441"},
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T04:00:29.512364"},
]


def test_sort_by_date_if_same_dates() -> None:
    assert sort_by_date(one_date_operations_list, True) == one_date_operations_list_reversive_sorted


list_of_incorrect_and_nonstandard_dates = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-02-30T04:00:29.512364"},
    {"id": 615064591, "state": "CANCELED", "date": "10.04.2010"},
]


def test_sort_by_date_wrong_date() -> None:
    with pytest.raises(ValueError) as exc_info:
        sort_by_date(list_of_incorrect_and_nonstandard_dates)

    assert str(exc_info.value) == "Invalid ISO date"
