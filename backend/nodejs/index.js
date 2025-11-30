const express = require('express');
const app = express();
app.use(express.json());

let telemetry = { odom: null, obstacles: [] };

app.get('/telemetry/live', (req, res) => res.json(telemetry));

app.post('/navigation/autodock', (req, res) => {
  const goal = req.body;
  const path = Array.from({length:11}, (_,i)=>({x: goal.x * i/10, y: goal.y * i/10}));
  res.json({status:'ok', path});
});

app.post('/ai/detect_collision', (req, res) => {
  const obstacles = req.body.obstacles || [];
  const collision = obstacles.some(o => Math.hypot(o.x||0, o.y||0) < 5.0);
  res.json({collision});
});

app.get('/system/health', (req,res) => res.json({battery_pct:78, autonomy_mode:'assisted', last_event:'All nominal'}));

app.listen(3000, () => console.log('Node API listening on 3000'));
