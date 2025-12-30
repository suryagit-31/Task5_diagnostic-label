def diagnostic_label(intensity_score, region_size):
    if intensity_score < 40 and region_size < 30:
        return "Normal"
    elif intensity_score > 70 and region_size > 60:
        return "High Risk"
    else:
        return "Needs Review"
    
if __name__ == "__main__":
    
    intensity_score = float(input("Enter intensity score: "))
    region_size = float(input("Enter region size: "))

    result = diagnostic_label(intensity_score, region_size)

    print("\nDiagnostic Result:", result)
