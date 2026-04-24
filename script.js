function getPlan() {
  let goal = document.getElementById("goal").value;

  fetch(`http://127.0.0.1:8000/meal?goal=${goal}`)
    .then(res => res.json())
    .then(data => {
      document.getElementById("output").innerText = data.plan;
    })
    .catch(err => {
      document.getElementById("output").innerText = "Error connecting to backend";
    });
}
