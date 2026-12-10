import pandas as pd

def boolean_filter(data: dict, column: str, threshold: float) -> dict:
    """
    Returns filtered_data as a dictionary of lists and count as an integer.
    """
    df = pd.DataFrame(data)
    mask = df[column].gt(threshold)
    return {
        "filtered_data": df.loc[mask].to_dict(orient="list"),
        "count": mask.sum()
        
    }
    
    
