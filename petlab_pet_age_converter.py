"""Pet Age Converter - non-linear human-equivalent age models."""
import math

def dog_human_years(age, size="medium"):
    if age <= 0: return 0.0
    # UCSD 2020 epigenetic clock for Labradors, adjusted by size lifespan
    base = 16 * math.log(age) + 31 if age >= 1 else age * 15
    size_adj = {"small": -2, "medium": 0, "large": 3, "giant": 6}[size]
    # Size effect grows with age
    return max(0.0, base + size_adj * min(1.0, age / 8))

def cat_human_years(age):
    if age <= 0: return 0.0
    if age < 1: return age * 15
    if age < 2: return 15 + (age - 1) * 9
    return 24 + (age - 2) * 4

def dog_stage(age, size="medium"):
    senior_at = {"small": 11, "medium": 10, "large": 8, "giant": 7}[size]
    if age < 1: return "puppy"
    if age < 2: return "adolescent"
    if age < senior_at: return "adult"
    if age < senior_at + 3: return "senior"
    return "geriatric"

def cat_stage(age):
    for limit, label in [(0.5,"kitten"),(2,"junior"),(6,"prime"),(10,"mature"),
                         (14,"senior"),(float("inf"),"geriatric")]:
        if age < limit: return label

TIPS = {"puppy": "Socialise, vaccinate, 3-4 small meals", "kitten": "Play, vaccinate, litter train",
        "adolescent": "Training consistency, energy outlets", "junior": "Annual vet check, weight watch",
        "adult": "Annual vet, dental care, exercise routine", "prime": "Annual vet, dental care",
        "mature": "Twice-yearly vet, watch weight/kidneys", "senior": "Twice-yearly vet, joint & blood work",
        "geriatric": "Comfort care, frequent vet visits, soft bedding"}

def convert(species, name, age, size="medium"):
    if species == "dog":
        human, stage = dog_human_years(age, size), dog_stage(age, size)
    else:
        human, stage = cat_human_years(age), cat_stage(age)
    print(f"{name}: {age} yr {species} ({size}) = ~{human:.0f} human years, stage: {stage}")
    print(f"   Care tip: {TIPS.get(stage, '')}")
    return human

if __name__ == "__main__":
    convert("dog", "Bruno", 3, "large")
    convert("dog", "Coco", 10, "small")
    convert("dog", "Rocky", 8, "giant")
    convert("cat", "Whiskers", 3)
    convert("cat", "Old Tom", 14)
    print("\nAge table (pet age -> dog medium / cat human years):")
    for age in [0.5, 1, 2, 3, 5, 7, 10, 12, 15]:
        print(f"  {age:4.1f} yrs -> dog {dog_human_years(age):5.1f} | cat {cat_human_years(age):5.1f}")

# --- Extra: lifespan comparison and milestones ---
LIFESPAN={"dog_small":(12,16),"dog_medium":(10,13),"dog_large":(8,12),
          "dog_giant":(7,10),"cat":(13,17),"rabbit":(8,12),"budgie":(10,15)}

def life_fraction(species_key,age):
    lo,hi=LIFESPAN[species_key]
    mid=(lo+hi)/2
    return round(age/mid*100), f"typical lifespan {lo}-{hi} years"

def milestones(species):
    if species=="dog":
        return {"eyes open":"10-14 days","weaned":"6-8 weeks","adult teeth":"6-7 months",
                "fully grown":"12-24 months (size dependent)"}
    return {"eyes open":"7-10 days","weaned":"6-8 weeks","adult teeth":"6-7 months",
            "fully grown":"12-18 months"}

def senior_screening_age(species,size="medium"):
    return {"small":11,"medium":10,"large":8,"giant":7}.get(size,10) if species=="dog" else 11

if __name__=="__main__":
    print("Bruno life fraction:", life_fraction("dog_large",3))
    print("Whiskers life fraction:", life_fraction("cat",3))
    print("Dog milestones:", milestones("dog"))
    print("Senior screening from: large dog", senior_screening_age("dog","large"),
          "yrs, cat", senior_screening_age("cat"), "yrs")
