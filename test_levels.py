from get_data.level_data import LevelsData

data = LevelsData.model_validate({
    "levels": [
        {"number": 1, "size": [25, 25]},
        {"number": 2, "size": [30, 30], "time_limit": 120}
    ]
})

print(data.levels[0].size)
print(data.levels[1].time_limit)