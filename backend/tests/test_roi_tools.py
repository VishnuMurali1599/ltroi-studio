from app.tools.roi_tools import calculate_roi

# print(calculate_roi(100000,200000))

result = calculate_roi.invoke(
    {
        "investment":1000000,
        "revenue": 2500000
    }
)

print(result)