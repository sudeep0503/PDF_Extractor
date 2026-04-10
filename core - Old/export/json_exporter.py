import json
import numpy as np


def convert_numpy(obj):
    """
    Recursively convert numpy types to native Python types
    """

    if isinstance(obj, dict):
        return {k: convert_numpy(v) for k, v in obj.items()}

    elif isinstance(obj, list):
        return [convert_numpy(i) for i in obj]

    elif isinstance(obj, tuple):
        return tuple(convert_numpy(i) for i in obj)

    elif isinstance(obj, np.integer):
        return int(obj)

    elif isinstance(obj, np.floating):
        return float(obj)

    elif isinstance(obj, np.ndarray):
        return obj.tolist()

    else:
        return obj


def export_json(data, path):
    clean_data = convert_numpy(data)

    with open(path, "w") as f:
        json.dump(clean_data, f, indent=2)