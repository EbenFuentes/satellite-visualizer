<template>
  <div>
    <VueDatePicker v-model="date"></VueDatePicker>
    <p>Selected Date: {{ date }}</p>
    <div id="mapid" style="height:512px; width:545px"></div> <!-- Map container -->
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import VueDatePicker from '@vuepic/vue-datepicker';
import '@vuepic/vue-datepicker/dist/main.css';
import axios from 'axios';
import L from 'leaflet';


// Reactive data
const date = ref();
const dopData = ref([]);  // Will hold the data fetched from the backend

// Define the 'z' grid
const z = ref([]); // Add this line to initialize the 'z' grid, which will hold the PDOP values

// Fetch data from backend
const fetchDataFromBackend = async () => {
  try {
    const response = await axios.get('http://localhost:8000/data/dop');
    dopData.value = response.data.results;  // Store the response data
    console.log(dopData.value);  // Check the structure of the data
    await updateZValues();
    initializeMap();
  } catch (error) {
    console.error('Error fetching data from backend', error);
  }
};

// Function to get indices based on latitude and longitude
const getIndices = (lat, lng) => {
  const interval = 0.72;
  const i = Math.round((91.44 - lat) / interval); // Adjust with your latMax
  const j = Math.round((lng + 181.44) / interval); // Adjust with your lngMin
  return { i, j };
};

// Function to update Z values (PDOP values) on the map
const updateZValues = () => {
  dopData.value.forEach(({ Latitude, Longitude, PDOP }) => {
    const { i, j } = getIndices(Latitude, Longitude);
    if (i >= 0 && i < z.value.length && j >= 0 && j < z.value[i].length) {
      z.value[i][j] = Math.floor(PDOP);
    }
  });
};

// Initialize the Leaflet map
const initializeMap = () => {
  // Check if the map container exists before initializing
  if (!document.getElementById('mapid')) return;

  const map = L.map('mapid').setView([51.505, -0.09], 13); // Set the initial position and zoom level

  // Add tile layer (default OpenStreetMap tiles)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
  }).addTo(map);

  // Optional: Add a marker to the map for the initial center (just as an example)
  L.marker([51.505, -0.09]).addTo(map)
    .bindPopup('A sample marker')
    .openPopup();
};

// Call this onMounted to fetch the data and initialize the map
onMounted(() => {
  fetchDataFromBackend();
});
</script>

<style>
#mapid {
  height: 100%; /* Ensure the map has a full height */
  width: 100%;  /* Ensure the map fills its container */
  background-color: black; /* Optional, but for styling */
}
</style>
