import define1 from "./e93997d5089d7165@2303.js";

// THIS NEEDS TO BE FIXED
function _txt(FileAttachment,date) {
  return FileAttachment(date.value).text();
}
// THIS NEEDS TO BE FIXED
function _createGeoJson(txt) {
  return txt.map((Object) => {
    return {
      type: "Feature",
      geometry: {
        type: "Point",
        coordinates: [+Object.Longitude, +Object.Latitude],
      },
      properties: {
        dop: +Object.DOP,
      },
    };
  });
}

function _world_json(FileAttachment) {
  return FileAttachment("globe.json").json();
}

function _domain() {
  return [0, 1.9, 2.8, 3.7, 4.6, 5.5, 6.4, 7.3, 8.2, 9.1, 10];
}

function _colors() {
  return ["#00ff00","#00bb00","#009300","#067400","#4a9600","#90a700","#a79900","#a78300","#cc6500","#cc1b00",];
}

function _scale(d3, domain, colors) {
  return d3
    .scaleLinear()
    .domain(domain)
    .range(colors)
    .interpolate(d3.interpolateLab);
}

function* _earthDOP(d3,DOM,world_json,scale,domain,createGeoJson, proj, mapOutline,visWidth,margin,visHeight, path,polygons,usa) {


  const svg = d3.create('svg')
      .attr('width', visWidth + margin.left + 1000)
      .attr('height', visHeight + margin.top + margin.bottom+50);

  const g = svg.append('g')
      .attr('transform', `translate(${margin.left}, ${margin.top})`);

  var projection = proj.value;

  const initialScale = projection.scale();

  const sensitivity = 50;

  g
  .call(
    d3.drag().on("drag", () => {
      const rotation = projection.rotate();
      const k = sensitivity / projection.scale();
      projection.rotate([rotation[0] + d3.event.dx * k, rotation[1] - d3.event.dy * k,]);
      path = d3.geoPath().projection(projection);
      g.selectAll("path").attr("d", path);
    
    g
    .append("g")
    .selectAll("path")
    .data(world_json.features)
    .enter()
    .append("path")
    .attr("class", "world")
    .attr("d", path);
    })
  )
  .call(
    d3.zoom().on("zoom", () => {
      g.attr("transform", d3.event.transform);
    }));
    
  
  //Outline of Map Drawn
    g
    .append('path')
    .attr('d', path(mapOutline))
    .attr('stroke', 'white')
    .attr("fill", "red")
    .attr('opacity',1);
    
    g
    .append("path")
    .datum(usa)
    .attr("class", "usa")
    .attr("d", path);
    g
    .selectAll(".voronoi")
    .data(
      polygons.features.filter(d => d.properties.site.properties.trend != 0)
    )
    .join("path")
    .attr("class", "voronoii")
    .style("fill", (d) => (d ? scale(d.properties.site.properties.dop ): "black"))
     .style("stroke", (d) => (d ? scale(d.properties.site.properties.dop ): "black"))
    .attr("d", path)
    .attr("stroke", "none");

    g.append("path")
    .datum(usa)
    .attr("class", "usa")
    .attr("d", path);
 
    g
    .append("g")
    .selectAll("path")
    .data(world_json.features)
    .enter()
    .append("path")
    .attr("class", "world")
    .attr("d", path);


 svg
 .append("rect")
 .attr("x", 100)
 .attr("y", 100)
 .attr("width", 120)
 .attr("height", 340)
 .style("fill", "gray")
 .attr("transform", "translate(850,100)")
 .style("opacity", 0.6);

 const d = svg.append("text")
 .attr("x", 960)
 .attr("y", 230)
 .attr("font-size", 17)
 .attr("fill", "black")
 .text("PDOP SCALE");
  svg
    .selectAll("colors")
    .data(domain)
    .enter()
    .append("rect")
    .attr("x", 100)
    .attr("y", function (d, i) {return 90 + i * 25;})
    .attr("width", 20)
    .attr("height", 20)
    .style("fill", function (d) {return scale(d);})
    .attr("transform", "translate(875,155)");

  //color label
  svg
    .selectAll("label")
    .data(domain)
    .enter()
    .append("text")
    .attr("x", 120)
    .attr("y", function (d, i) {return 100 + i * 25;})
    .style("fill", function (d) {return scale(d);})
    .text(function (d) {return d;})
    .attr("text-anchor", "right")
    .attr("font-family", "sans-serif")
    .style("font-size", "1.5em")
    .style("alignment-baseline", "right")
    .attr("transform", "translate(895,160)")
    .style("opacity", 1);

  yield svg.node();
}

function _40(html) {
  return html`<style>
    .world {
      fill: none;
      stroke: white;
      stroke-width: 1.5px;
    }
  .voronoii{
    stroke: none;
  }
  .usa {
    fill: none;
    stroke: white;
    stroke-width: 1.5px;
  }
  </style>`;
}

function _projs(d3,visWidth,visHeight,margin,mapOutline){
  return(
  [ 
    {name: "Flat Earth", value: d3.geoNaturalEarth1().fitSize([visWidth, visHeight], mapOutline)}, 
    {name: "Globe", value: d3.geoOrthographic().scale(250).center([0, 0]).translate([( (visWidth + margin.left + 1000 )/ 4), ((visHeight + margin.top + margin.bottom+50 )/ 2)])}
  ]
  )}

  function _projInput(d3,html,projs){return(
    function projInput({name = "", value} = {}) {
      const dropdown = html`<form type="button" class = "projection">
                          <select class="projectionPick" name=i>${projs.map(p => { return Object.assign(html`<option>`, {textContent: p.name,selected: p.name === value});})}</select> 
                            <i style="font-size:larger;">${name}</i>`;
        dropdown.onchange = () => dropdown.dispatchEvent(new CustomEvent("input"));
        dropdown.oninput = () => dropdown.value = projs[dropdown.i.selectedIndex];
        dropdown.oninput();
      return dropdown;
    }
    )}

function _proj(projInput,URLSearchParams,html){return(
projInput({
  name: "Choose Projection",
  value:
    new URLSearchParams(html`<a  href>`.search).get("proj") || null
})
)}
function _dates(d3){return(
  [
    {name: "Select Below", value: "nothing.csv"},
    {name: "Visualize Your Selection", value: "output.csv"}

  ]

  )}

function _dateInput(d3,html,dates){return(
  function dateInput({name = "", value} = {}) {
    const form = html`<form type="button" class = "date" > 
              <select class = "datePick" name=i>${dates.map(p => { return Object.assign(html`<option>`, {textContent: p.name,selected: p.name === value});})}</select> 
              <i class= "maybe" style="font-size:larger;">${name}</i>`;
      form.onchange = () => form.dispatchEvent(new CustomEvent("input"));
      form.oninput = () => form.value = dates[form.i.selectedIndex];
      form.oninput();
      return form;
    }
  )}

function _date(dateInput,URLSearchParams,html){return(
  dateInput({
    name: "Choose Date",
    value:
      new URLSearchParams(html`<a  href>`.search).get("date") ||
      "nothing.csv"
  })
  )}




function _path(d3, proj) {
  return d3.geoPath().projection(proj.value);
}
function _mapOutline(d3){return(
  d3.geoGraticule().outline()
  )}
  
function _margin(){return(
  {top: 0, right: 0, bottom: 0, left: 0}
  )}
  
  function _visWidth(margin){return(
  900 - margin.top - margin.bottom
  )}
  
  function _visHeight(margin){return(
  500 - margin.left - margin.right
  )}
  function _polygons(d3,createGeoJson){return(
    d3
      .geoVoronoi({ type: "FeatureCollection", features: createGeoJson })
      .polygons()
    )}
  function _states(FileAttachment){return(
      FileAttachment("states.json").json()
      )}

function _usa(topojson,states){return(
  topojson.mesh(states, states.objects.states, (a, b) => a !== b)
  )}
      
function _d3(require) {
  return require("d3@5", "d3-geo-voronoi");
}

function _topojson(require) {
  return require("topojson-client@3");
}
export default function define(runtime, observer) {
  const main = runtime.module();
  function toString() {
    return this.url;
  }
  const fileAttachments = new Map([
       [
      "globe.json",
      {
        url: new URL("globe.json", import.meta.url),
        mimeType: "application/json",
        toString,
      },
    ],
    [
      "states.json", 
      {
        url: new URL("f3338f3780b75ee12650159e8c2af33ab0a8abd39dd5584fcb99a3fd4633b9a949053a93bb9929314bbe02109625135a58466af3b593cb12d0c553b2281ea155.json", import.meta.url), 
        mimeType: "application/json",
         toString
        }
      ],
      [
        "output.csv",
        {
          url: new URL("output.csv", import.meta.url),
          mimeType: "text/csv",
          toString,
        },
      ], 
      [
        "nothing.csv",
        {
          url: new URL("nothing.csv", import.meta.url),
          mimeType: "text/csv",
          toString,
        },
      ]
  ]);

  main.builtin("FileAttachment", runtime.fileAttachments((name) => fileAttachments.get(name)));

  main.variable(observer("viewof date")).define("viewof date", ["dateInput","URLSearchParams","html"], _date);
  main.variable(("date")).define("date", ["Generators", "viewof date"], (G, _) => G.input(_));
  main.variable(("dates")).define("dates", ["d3"], _dates);
  main.variable(("dateInput")).define("dateInput", ["d3","html","dates"], _dateInput);
  main.variable(("projInput")).define("projInput", ["d3","html","projs"], _projInput);
  main.variable(("proj")).define("proj", ["Generators", "viewof proj"], (G, _) => G.input(_));
  main.variable(observer("viewof proj")).define("viewof proj", ["projInput","URLSearchParams","html"], _proj);
  main.variable(("projs")).define("projs", ["d3","visWidth", "visHeight", "margin" ,"mapOutline"], _projs);
  main.variable(observer()).define(["d3","DOM","world_json","scale","domain","createGeoJson","proj","mapOutline","visWidth","margin","visHeight", "path","polygons","usa"],_earthDOP);
  main.variable(observer()).define(["html"], _40);
  main.variable("d3").define("d3", ["require"], _d3);
  main.variable("world_json").define("world_json", ["FileAttachment"], _world_json);
  main.variable(("csv")).define("csv", ["FileAttachment","date"], _csv);
  main.variable(("createGeoJson")).define("createGeoJson", ["csv"], _createGeoJson);
  main.variable(("domain")).define("domain", _domain);
  main.variable(("colors")).define("colors", _colors);
  main.variable(("scale")).define("scale", ["d3", "domain", "colors"], _scale);
  main.variable(("mapOutline")).define("mapOutline", ["d3"], _mapOutline);
  main.variable(("margin")).define("margin", _margin);
  main.variable(("path")).define("path",["d3", "proj"], _path);
  main.variable(("visWidth")).define("visWidth", ["margin"], _visWidth);
  main.variable(("visHeight")).define("visHeight", ["margin"], _visHeight);
  main.variable(("polygons")).define("polygons", ["d3","createGeoJson"], _polygons);
  main.variable(("states")).define("states", ["FileAttachment"], _states);
  main.variable(("usa")).define("usa", ["topojson","states"], _usa);
  main.variable(("topojson")).define("topojson", ["require"], _topojson);
  const child1 = runtime.module(define1);
  main.import("radio", child1);
  return main;
}