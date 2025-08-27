import os
import math
import pandas as pd
import matplotlib.pyplot as plt


def split_path(path):
    """
    Split a Path string like "A/B/C" into a dict with keys
    'Category', 'Subcategory', 'Subsubcategory'.
    """
    parts = path.split('/') if isinstance(path, str) else []
    return {
        "Category": parts[0] if len(parts) > 0 else None,
        "Subcategory": parts[1] if len(parts) > 1 else None,
        "Subsubcategory": parts[2] if len(parts) > 2 else None
    }


def parse_value(val):
    """
    Convert the 'Value' string into a float.
    - If it's already a float (or NaN), return it as-is.
    - If the string has more than one period, treat them as thousands separators:
        e.g. "750.719.167" -> "750719167" -> 750719167.0
    - Otherwise treat a single period as the decimal point.
    """
    if isinstance(val, float):
        return val
    s = str(val)
    if s.count('.') > 1:
        # remove all dots, e.g. "750.719.167" -> "750719167"
        s = s.replace('.', '')
    try:
        return float(s)
    except ValueError:
        return float('nan')


def build_hierarchy(df):
    """
    Given a DataFrame df with columns [Category, Subcategory, Subsubcategory, Value],
    build a nested dictionary structure:

      hierarchy = {
        category_name: {
           "_value": <category_value>,
           "subcats": {
             subcat_name: {
               "_value": <subcat_value>,
               "subsubs": {
                  subsub_name: <subsub_value>,
                  ...
               }
             },
             ...
           }
        },
        ...
      }
    """
    hierarchy = {}
    for _, row in df.iterrows():
        cat   = row['Category']
        sub   = row['Subcategory']
        sub2  = row['Subsubcategory']
        val   = row['Value']

        # Ensure top-level category exists
        if cat not in hierarchy:
            hierarchy[cat] = {"_value": 0.0, "subcats": {}}
        # If this row has no Subcategory, it's the top-level aggregator:
        if sub is None:
            hierarchy[cat]["_value"] = val
            continue

        # Otherwise, ensure subcat exists under this category
        if sub not in hierarchy[cat]["subcats"]:
            hierarchy[cat]["subcats"][sub] = {"_value": 0.0, "subsubs": {}}
        # If this row has no Subsubcategory, it's the subcategory aggregator:
        if sub2 is None:
            hierarchy[cat]["subcats"][sub]["_value"] = val
            continue

        # Otherwise, this is a subsubcategory leaf:
        hierarchy[cat]["subcats"][sub]["subsubs"][sub2] = val

    return hierarchy


def plot_three_level_polar_with_curved_labels(hierarchy):
    """
    Draw a three-level nested “pie” via polar bars, placing each label inside
    its wedge and deciding whether to rotate tangentially or radially if the wedge
    is very narrow.

      • Outer ring   = Categories      (radius ~ 1.0)
      • Middle ring  = Subcategories   (radius ~ 0.7)
      • Inner ring   = Subsubcategories(radius ~ 0.4)

    If a wedge’s angular width < narrow_threshold (in radians), then rotate the label
    radially (pointing from center outward). Otherwise, rotate tangentially (to follow the arc).
    """
    # 1. Compute total of top-level categories
    total = sum(cat_info["_value"] for cat_info in hierarchy.values())

    # 2. Radii and thickness
    r_outer     = 1.0
    width_outer = 0.3
    r_mid       = r_outer - width_outer
    width_mid   = 0.3
    r_inner     = r_mid - width_mid
    width_inner = 0.3

    # 3. Set a threshold below which we consider a wedge “too narrow” (e.g. 10° ≈ 0.174 radians)
    narrow_threshold = 30 * math.pi / 180

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    ax.set_axis_off()  # hide the default grid and axis

    # 4. Walk through each category in insertion order
    cum_angle = 0.0  # running start angle (in radians)
    for cat_name, cat_info in hierarchy.items():
        cat_val = cat_info["_value"]
        if cat_val <= 0 or math.isnan(cat_val):
            continue

        # 4a. Angular span of this category
        theta_cat_width = (cat_val / total) * 2 * math.pi
        theta_cat_start = cum_angle
        theta_cat_mid   = theta_cat_start + (theta_cat_width / 2)

        # Draw the outer (category) wedge
        ax.bar(
            x=theta_cat_start,
            height=width_outer,
            width=theta_cat_width,
            bottom=r_outer - width_outer,
            align='edge',
            edgecolor='white',
            linewidth=1.0,
            color=None  # default color cycle
        )

        # Decide rotation style for category label:
        if theta_cat_width < narrow_threshold:
            # Very narrow wedge → rotate radially (point outward)
            rot_deg = (theta_cat_mid * 180 / math.pi)
            # Keep text upright:
            if rot_deg > 90 and rot_deg < 270:
                rot_deg += 180
            ha, va = 'center', 'center'
        else:
            # Wide enough → rotate tangentially (to follow the arc)
            rot_deg = (theta_cat_mid * 180 / math.pi) - 90
            ha, va = 'center', 'center'

        # Place category label INSIDE its wedge, at the radial midpoint
        ax.text(
            x=theta_cat_mid,
            y=r_outer - (width_outer / 2),
            s=cat_name,
            rotation=rot_deg,
            rotation_mode='anchor',
            ha=ha,
            va=va,
            fontsize=11,
            wrap=True
        )

        # 4b. Subcategories
        cum_sub_angle = theta_cat_start
        for sub_name, sub_info in cat_info["subcats"].items():
            sub_val = sub_info["_value"]
            if sub_val <= 0 or math.isnan(sub_val):
                cum_sub_angle += (sub_val / total) * 2 * math.pi
                continue

            theta_sub_width = (sub_val / total) * 2 * math.pi
            theta_sub_start = cum_sub_angle
            theta_sub_mid   = theta_sub_start + (theta_sub_width / 2)

            # Draw the middle (subcategory) wedge
            ax.bar(
                x=theta_sub_start,
                height=width_mid,
                width=theta_sub_width,
                bottom=r_mid - width_mid,
                align='edge',
                edgecolor='white',
                linewidth=1.0,
                color=None
            )

            # Decide rotation style for subcategory label:
            if theta_sub_width < narrow_threshold:
                rot_deg = (theta_sub_mid * 180 / math.pi)
                if rot_deg > 90 and rot_deg < 270:
                    rot_deg += 180
                ha, va = 'center', 'center'
            else:
                rot_deg = (theta_sub_mid * 180 / math.pi) - 90
                ha, va = 'center', 'center'

            # Place subcategory label INSIDE its wedge, at radial midpoint
            ax.text(
                x=theta_sub_mid,
                y=r_mid - (width_mid / 2),
                s=sub_name,
                rotation=rot_deg,
                rotation_mode='anchor',
                ha=ha,
                va=va,
                fontsize=9,
                wrap=True
            )

            # 4c. Subsubcategories
            cum_subsub_angle = theta_sub_start
            for sub2_name, sub2_val in sub_info["subsubs"].items():
                if sub2_val <= 0 or math.isnan(sub2_val):
                    cum_subsub_angle += (sub2_val / total) * 2 * math.pi
                    continue

                theta_sub2_width = (sub2_val / total) * 2 * math.pi
                theta_sub2_start = cum_subsub_angle
                theta_sub2_mid   = theta_sub2_start + (theta_sub2_width / 2)

                # Draw the inner (subsubcategory) wedge
                ax.bar(
                    x=theta_sub2_start,
                    height=width_inner,
                    width=theta_sub2_width,
                    bottom=r_inner - width_inner,
                    align='edge',
                    edgecolor='white',
                    linewidth=1.0,
                    color=None
                )

                # Decide rotation style for subsubcategory label:
                if theta_sub2_width < narrow_threshold:
                    rot_deg = (theta_sub2_mid * 180 / math.pi)
                    if rot_deg > 90 and rot_deg < 270:
                        rot_deg += 180
                    ha, va = 'center', 'center'
                else:
                    rot_deg = (theta_sub2_mid * 180 / math.pi) - 90
                    ha, va = 'center', 'center'

                # Place subsubcategory label INSIDE its wedge
                ax.text(
                    x=theta_sub2_mid,
                    y=r_inner - (width_inner / 2),
                    s=sub2_name,
                    rotation=rot_deg,
                    rotation_mode='anchor',
                    ha=ha,
                    va=va,
                    fontsize=8,
                    wrap=True
                )

                cum_subsub_angle += theta_sub2_width

            cum_sub_angle += theta_sub_width

        cum_angle += theta_cat_width

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # 1. Point to your CSV file
    CSV_FILE = os.path.join(os.path.dirname(__file__), "ProcessNew1.csv")

    # 2. Read the CSV (semicolon-delimited)
    df = pd.read_csv(CSV_FILE, delimiter=';')

    # 3. Filter only rows where HeadCategory == True
    df = df[df['HeadCategory'] == True]

    # 4. Split 'Path' into Category / Subcategory / Subsubcategory
    split_cols = df['Path'].apply(split_path).apply(pd.Series)
    df = pd.concat([df, split_cols], axis=1)

    # 5. Select only the 4 columns we need
    result = df[['Category', 'Subcategory', 'Subsubcategory', 'Value']].copy()

    # 6. Convert Value → float (strip out “.” as thousands sep if needed)
    result['Value'] = result['Value'].apply(parse_value)

    # 7. Drop any rows whose Value is NaN
    result = result.dropna(subset=['Value'])

    # 8. Build the nested dictionary
    hierarchy = build_hierarchy(result)

    # 9. Plot with curved (rotated) labels, rotating radially if the wedge is very narrow
    plot_three_level_polar_with_curved_labels(hierarchy)
