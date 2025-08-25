import os
import base64
import requests
import json  # Add this line
import tkinter as tk
from tkinter import filedialog


def call_plant_id_api(encoded_image, api_key):
    """
    Send image to Plant.id health assessment API
    Returns: API response as JSON
    """

    url = "https://api.plant.id/v3/health_assessment"

    # Plant.id request structure (updated based on API response)
    payload = {
        "images": [encoded_image],
        "similar_images": True,  # Gets reference images
        "health": "all",  # Get all health assessment data
        "symptoms": True  # Include symptom details
    }

    headers = {
        "Content-Type": "application/json",
        "Api-Key": api_key
    }

    try:
        response = requests.post(url, json=payload, headers=headers)

        # Basic error handling
        if response.status_code in [200, 201]:  # Both success codes
            return response.json()
        else:
            print(f"API Error: {response.status_code}")
            print(f"Error message: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return None


def load_and_encode_image(file_path):
    """
    Load image from file path and encode as base64
    Returns: base64 encoded string
    """
    try:
        file1 = open(file_path, "rb")
        image_data = file1.read()
        file1.close()

        base64_encoded_data = base64.b64encode(image_data)
        base64_string = base64_encoded_data.decode('utf-8')

        return base64_string

    except FileNotFoundError:
        print(f"❌ Error: Could not find image file '{file_path}'")
        print("   Please check the path and try again.")
        return None

def assess_plant_health(image_path):
    """
    Complete workflow: load image → encode → call API
    Returns: health assessment data
    """
    encoded_image = load_and_encode_image(image_path)
    if encoded_image is None:
        return None

    api_key = "Zez692UAfwCNicC8Ta3Byc9zPhb52mbVeiNeRtySZwbwp7gB1q"
    health_data = call_plant_id_api(encoded_image, api_key)

    return health_data


def display_results(health_data):
    """
    Comprehensive plant health analysis display
    """
    result = health_data.get('result', {})

    # Plant identification with confidence
    plant_info = result.get('is_plant', {})
    plant_confidence = plant_info.get('probability', 0) * 100

    if plant_info.get('binary'):
        print(f"🌱 HELL YEAH ISSA PLANT ({plant_confidence:.1f}% confidence)")
    else:
        print(f"🚫 HELL NAH THAT AINT NO PLANT ({plant_confidence:.1f}% confidence)")

    # Health status with detailed probability
    health_info = result.get('is_healthy', {})
    health_probability = health_info.get('probability', 0) * 100

    if health_info.get('binary'):
        print(f"✅ HEALTHY! ({health_probability:.1f}% confidence)")
    else:
        print(f"❌ NOT HEALTHY! (Only {health_probability:.1f}% chance of being healthy)")

    print("\n" + "="*60)
    print("🔬 DETAILED DIAGNOSTIC ANALYSIS")
    print("="*60)

    # Disease/cause analysis
    disease_info = result.get('disease', {})
    suggestions = disease_info.get('suggestions', [])

    if suggestions:
        print(f"\n🎯 TOP {min(len(suggestions), 5)} MOST LIKELY CAUSES:")
        print("-" * 50)

        for i, issue in enumerate(suggestions[:5], 1):
            name = issue.get('name', 'Unknown')
            probability = issue.get('probability', 0) * 100

            # Add emoji based on cause type
            emoji = "🐛" if any(word in name.lower() for word in ['animalia', 'insecta', 'insect']) else \
                   "🍄" if 'fungi' in name.lower() else \
                   "💧" if 'water' in name.lower() else \
                   "🦠" if any(word in name.lower() for word in ['bacteria', 'virus']) else \
                   "🌿" if 'nutrient' in name.lower() else "⚠️"

            print(f"{i}. {emoji} {name}")
            print(f"   Probability: {probability:.1f}%")

            # Add interpretation
            if 'animalia' in name.lower() or 'insecta' in name.lower():
                print("   → Check for pests, insects, or other animal damage")
            elif 'fungi' in name.lower():
                print("   → Look for fungal infections, mold, or rot")
            elif 'water' in name.lower():
                print("   → Review your watering schedule and drainage")
            elif 'nutrient' in name.lower():
                print("   → Consider fertilization or soil quality")
            elif 'bacteria' in name.lower():
                print("   → Possible bacterial infection - may need treatment")

            print()

    # Symptom analysis
    symptom_info = result.get('symptom', {})
    symptom_suggestions = symptom_info.get('suggestions', [])

    if symptom_suggestions:
        print("🔍 VISIBLE SYMPTOMS DETECTED:")
        print("-" * 30)
        for symptom in symptom_suggestions:
            name = symptom.get('name', 'Unknown symptom')
            score = symptom.get('score', 0) * 100
            print(f"• {name} (Confidence: {score:.1f}%)")
        print()

    # Diagnostic questions
    question = disease_info.get('question')
    if question and question.get('text'):
        print("❓ DIAGNOSTIC QUESTION:")
        print("-" * 25)
        print(f"Q: {question['text']}")
        print("💡 Answer this to get more specific diagnosis!")
        print()

    # Summary and recommendations
    print("📋 SUMMARY & NEXT STEPS:")
    print("-" * 25)
    if suggestions:
        top_cause = suggestions[0].get('name', 'Unknown')
        if any(word in top_cause.lower() for word in ['animalia', 'insecta', 'insect']):
            print("🎯 PRIMARY CONCERN: Pest/Animal Damage")
            print("✅ Action Items:")
            print("   • Inspect leaves (top & bottom) for insects")
            print("   • Look for holes, chew marks, or webbing")
            print("   • Check soil for pests")
            print("   • Consider pest treatment if found")
        elif 'fungi' in top_cause.lower():
            print("🎯 PRIMARY CONCERN: Fungal Issue")
            print("✅ Action Items:")
            print("   • Improve air circulation")
            print("   • Reduce watering frequency")
            print("   • Remove affected leaves")
            print("   • Consider fungicide treatment")
        elif 'water' in top_cause.lower():
            print("🎯 PRIMARY CONCERN: Watering Issues")
            print("✅ Action Items:")
            print("   • Check soil drainage")
            print("   • Adjust watering schedule")
            print("   • Ensure proper pot drainage holes")
            print("   • Monitor soil moisture levels")

    print(f"\n🌡️  Analysis completed at {health_data.get('completed', 'unknown time')}")
    print("💚 Keep monitoring your plant's health!")




# Test function - we'll remove this later
def test_api_call():
    """
    Quick test with a tiny base64 image to verify API connection
    Replace 'your-api-key-here' with your actual API key
    """

    # This is a tiny 1x1 pixel PNG as base64 (just for testing API connection)
    tiny_test_image = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="

    api_key = "Zez692UAfwCNicC8Ta3Byc9zPhb52mbVeiNeRtySZwbwp7gB1q"  # Replace with your actual key

    print("Testing API connection...")
    result = call_plant_id_api(tiny_test_image, api_key)

    if result:
        print("API call successful!")
        display_results(result)
    else:
        print("API call failed")


if __name__ == "__main__":
    # Test with real plant photo
    image_path = "test_images/monstera.jpeg"
    print(f"Analyzing plant: {image_path}")

    health_data = assess_plant_health(image_path)

    if health_data:
        print("Analysis complete!")
        display_results(health_data)
    else:
        print("Analysis failed")
