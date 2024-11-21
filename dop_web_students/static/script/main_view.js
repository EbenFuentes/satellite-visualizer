import define1 from "./e93997d5089d7165@2303.js";



/* client set up that connect to influxdb*/

const Influx = require("influx");

const influx = new Influx.InfluxDB({
  host: 'locolhost',
  database: 'mydopdb',
  username: 'username',
  password: 'database'

});

// test connection
influx.ping()
  .then(() => console.log("connected to influxdb"))
  .catch(err => console.log("No connection to influx", err));





async function fetch_dop_data() {
  try{
    const response = await fetch("/data/dop");
    const data = await response.json();
    

    if(response.ok && data.results){
      return data.results;

    }
    else{
      throw new Error("Failed to load dop Data");

    }
  }catch(error){
    console.error("Error fetching dop data", error);
  }

}

function create_json(data){
  return data.map((object) =>{
    return {
      type: "Feature",
      geometry:{
        type:"Point",
        coordinates:[+object.Longitude, +Latitude],
      },
      properties: {
        dop: +object.DOP,
      },
    };
  });
}


async function visual_data(){
  const dop_data = await fetch_dop_data();
  if(dop_data){
    const geo_data = create_json(dop_data);
    console.log(geo_data);

  }
}

visual_data();

