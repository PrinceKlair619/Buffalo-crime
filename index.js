// requests info from the server 
function getData(){
  ajaxGetRequest("/BAR",plotBar);
  ajaxGetRequest("/PIE",plotPie);
}

function plotBar(arr){
  let data=JSON.parse(arr);
  let Input=[{
    x:Object.keys(data),
    y:Object.values(data),
    type:"bar"
  }];
let layout={
  title:"Incidents by Date",
  xaxis:{title: "Year"},
  yaxis:{title: "No. of Inicidents"}
};
  Plotly.newPlot('bardata', Input, layout);
}

function plotPie(arr){
  let data=JSON.parse(arr);
  let Input= [{
    values:Object.values(data),
    labels:Object.keys(data),
    type:"pie"
  }];
  let layout = {height: 400,width: 500};
  Plotly.newPlot("piedata", Input, layout);
}

function getHourData(){
  Hr=document.getElementById("hour").value;
  dict={"Input":Hr};
  Hour=JSON.stringify(dict);
  ajaxPostRequest("/Hour",Hour,plotLine);
}

function plotLine(arr){
  let data=JSON.parse(arr);
  let trace1= {
    x:Object.keys(data),
    y:Object.values(data),
    mode: 'lines+markers'
  };
  let Input=[trace1];
  let layout={
  title:"# of Incidents at " + document.getElementById("hour")["value"] + " Hundred Hours",
  xaxis:{title: "Year"},
  yaxis:{title: "No. of Inicidents"}
  };
  Plotly.newPlot("linedata", Input, layout);
}
