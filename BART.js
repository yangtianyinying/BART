/************* 
 * Bart *
 *************/

import { core, data, sound, util, visual, hardware } from 'https://pavlovia.org/lib/psychojs-2026.1.1.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;
//some handy aliases as in the psychopy scripts;
const { abs, sin, cos, PI: pi, sqrt } = Math;
const { round } = util;


// store info about the experiment session:
let expName = 'BART';  // from the Builder filename that created this script
let expInfo = {
    'participant': '001',
    'short name': '',
    'age': '',
    'gender': ["prefer not to say", "male", "female", "others"],
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// Run 'Before Experiment' code from code_safe
window.balloon = "";
window.last_balloon = "";
window.explode = false;
window.total_earn = 0;
window.text_last_balloon = "";
window.text_total_earn = "";
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color('black'),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(safeRoutineBegin());
flowScheduler.add(safeRoutineEachFrame());
flowScheduler.add(safeRoutineEnd());
const blocksLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(blocksLoopBegin(blocksLoopScheduler));
flowScheduler.add(blocksLoopScheduler);
flowScheduler.add(blocksLoopEnd);







flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'condition.xlsx', 'path': 'condition.xlsx'},
    {'name': 'pump.png', 'path': 'pump.png'},
    {'name': 'collect.png', 'path': 'collect.png'},
    {'name': 'balloon.png', 'path': 'balloon.png'},
    {'name': 'last_balloon.png', 'path': 'last_balloon.png'},
    {'name': 'total_earn.png', 'path': 'total_earn.png'},
    {'name': 'explode.png', 'path': 'explode.png'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2026.1.1';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["participant"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var safeClock;
var changethisClock;
var time_fix;
var time_explode;
var time_fix_rest;
var len_per_pump;
var half_len_balloon_begin;
var money;
var block;
var len_max;
var t_last_balloon;
var t_total_earn;
var text_start;
var trialClock;
var fix;
var key_resp_1;
var pump;
var collect;
var balloon;
var last_balloon;
var total_earn;
var text_last_balloon;
var text_total_earn;
var resultClock;
var explode;
var restClock;
var fix_rest;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "safe"
  safeClock = new util.Clock();
  // Initialize components for Routine "changethis"
  changethisClock = new util.Clock();
  // Run 'Begin Experiment' code from code_changeme
  time_fix = 1;
  time_explode = 1;
  time_fix_rest = 1;
  len_per_pump = 0.015;
  half_len_balloon_begin = 0.02;
  money = 0;
  block = 0;
  len_max = Number.parseInt((0.375 / len_per_pump));
  t_last_balloon = `￥  ${util.pad(Number.parseFloat(0.0).toFixed(2), 5)}`;
  t_total_earn = `￥  ${util.pad(Number.parseFloat(money).toFixed(2), 5)}`;
  
  text_start = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_start',
    text: '',
    font: 'Times New Roman',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.1,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  // Initialize components for Routine "trial"
  trialClock = new util.Clock();
  fix = new visual.ShapeStim ({
    win: psychoJS.window, name: 'fix', 
    vertices: 'cross', size:[0.05, 0.05],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color((1.0000, 1.0000, 1.0000)), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -1, 
    interpolate: true, 
  });
  
  key_resp_1 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  pump = new visual.ImageStim({
    win : psychoJS.window,
    name : 'pump', units : undefined, 
    image : 'pump.png', mask : undefined,
    anchor : 'bottom-center',
    ori : 0.0, 
    pos : [0, (- 0.45)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color('white'), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  collect = new visual.ImageStim({
    win : psychoJS.window,
    name : 'collect', units : undefined, 
    image : 'collect.png', mask : undefined,
    anchor : 'bottom-left',
    ori : 0.0, 
    pos : [(- 0.5), (- 0.45)], 
    draggable: false,
    size : [0.3, 0.18],
    color : new util.Color('white'), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  balloon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'balloon', units : undefined, 
    image : 'balloon.png', mask : undefined,
    anchor : 'bottom-center',
    ori : 0.0, 
    pos : [0, (- 0.25)], 
    draggable: false,
    size : 1.0,
    color : new util.Color('white'), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -5.0 
  });
  last_balloon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'last_balloon', units : undefined, 
    image : 'last_balloon.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.375, (- 0.4)], 
    draggable: false,
    size : [0.235, 0.1],
    color : new util.Color('white'), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -6.0 
  });
  total_earn = new visual.ImageStim({
    win : psychoJS.window,
    name : 'total_earn', units : undefined, 
    image : 'total_earn.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.375, (- 0.2)], 
    draggable: false,
    size : [0.235, 0.1],
    color : new util.Color('white'), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  text_last_balloon = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_last_balloon',
    text: '',
    font: 'Times New Roman',
    units: undefined, 
    pos: [0.42, (- 0.4)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('black'),  opacity: undefined,
    depth: -8.0 
  });
  
  text_total_earn = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_total_earn',
    text: '',
    font: 'Times New Roman',
    units: undefined, 
    pos: [0.42, (- 0.2)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('black'),  opacity: undefined,
    depth: -9.0 
  });
  
  // Initialize components for Routine "result"
  resultClock = new util.Clock();
  explode = new visual.ImageStim({
    win : psychoJS.window,
    name : 'explode', units : undefined, 
    image : 'explode.png', mask : undefined,
    anchor : 'bottom-center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : 1.0,
    color : new util.Color([1, 1, 1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  // Initialize components for Routine "rest"
  restClock = new util.Clock();
  fix_rest = new visual.ShapeStim ({
    win: psychoJS.window, name: 'fix_rest', 
    vertices: 'cross', size:[0.05, 0.05],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color('white'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -1, 
    interpolate: true, 
  });
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var safeMaxDurationReached;
var safeMaxDuration;
var safeComponents;
function safeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'safe' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    safeClock.reset(routineTimer.getTime());
    routineTimer.add(0.500000);
    safeMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('safe.started', globalClock.getTime());
    safeMaxDuration = 0.5
    // keep track of which components have finished
    safeComponents = [];
    
    for (const thisComponent of safeComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function safeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'safe' ---
    // get current time
    t = safeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > safeMaxDuration) {
        safeMaxDurationReached = true
        continueRoutine = false
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of safeComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function safeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'safe' ---
    for (const thisComponent of safeComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('safe.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (safeMaxDurationReached) {
        safeClock.add(safeMaxDuration);
    } else {
        safeClock.add(0.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var blocks;
function blocksLoopBegin(blocksLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    blocks = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 3, method: TrialHandler.Method.SEQUENTIAL,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'blocks'
    });
    psychoJS.experiment.addLoop(blocks); // add the loop to the experiment
    currentLoop = blocks;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisBlock of blocks) {
      snapshot = blocks.getSnapshot();
      blocksLoopScheduler.add(importConditions(snapshot));
      blocksLoopScheduler.add(changethisRoutineBegin(snapshot));
      blocksLoopScheduler.add(changethisRoutineEachFrame());
      blocksLoopScheduler.add(changethisRoutineEnd(snapshot));
      const trialsLoopScheduler = new Scheduler(psychoJS);
      blocksLoopScheduler.add(trialsLoopBegin(trialsLoopScheduler, snapshot));
      blocksLoopScheduler.add(trialsLoopScheduler);
      blocksLoopScheduler.add(trialsLoopEnd);
      blocksLoopScheduler.add(restRoutineBegin(snapshot));
      blocksLoopScheduler.add(restRoutineEachFrame());
      blocksLoopScheduler.add(restRoutineEnd(snapshot));
      blocksLoopScheduler.add(blocksLoopEndIteration(blocksLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


var trials;
function trialsLoopBegin(trialsLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    trials = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.FULLRANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'condition.xlsx',
      seed: undefined, name: 'trials'
    });
    psychoJS.experiment.addLoop(trials); // add the loop to the experiment
    currentLoop = trials;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisTrial of trials) {
      snapshot = trials.getSnapshot();
      trialsLoopScheduler.add(importConditions(snapshot));
      trialsLoopScheduler.add(trialRoutineBegin(snapshot));
      trialsLoopScheduler.add(trialRoutineEachFrame());
      trialsLoopScheduler.add(trialRoutineEnd(snapshot));
      trialsLoopScheduler.add(resultRoutineBegin(snapshot));
      trialsLoopScheduler.add(resultRoutineEachFrame());
      trialsLoopScheduler.add(resultRoutineEnd(snapshot));
      trialsLoopScheduler.add(trialsLoopEndIteration(trialsLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function trialsLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(trials);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function trialsLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function blocksLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(blocks);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function blocksLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var changethisMaxDurationReached;
var t_start;
var changethisMaxDuration;
var changethisComponents;
function changethisRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'changethis' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    changethisClock.reset(routineTimer.getTime());
    routineTimer.add(1.500000);
    changethisMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_changeme
    block += 1;
    t_start = `block ${block}/3`;
    
    text_start.setText(t_start);
    psychoJS.experiment.addData('changethis.started', globalClock.getTime());
    changethisMaxDuration = null
    // keep track of which components have finished
    changethisComponents = [];
    changethisComponents.push(text_start);
    
    for (const thisComponent of changethisComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function changethisRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'changethis' ---
    // get current time
    t = changethisClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *text_start* updates
    if (t >= 0.0 && text_start.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_start.tStart = t;  // (not accounting for frame time here)
      text_start.frameNStart = frameN;  // exact frame index
      
      text_start.setAutoDraw(true);
    }
    
    
    // if text_start is active this frame...
    if (text_start.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (text_start.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      text_start.tStop = t;  // not accounting for scr refresh
      text_start.frameNStop = frameN;  // exact frame index
      // update status
      text_start.status = PsychoJS.Status.FINISHED;
      text_start.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of changethisComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function changethisRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'changethis' ---
    for (const thisComponent of changethisComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('changethis.stopped', globalClock.getTime());
    if (routineForceEnded) {
        routineTimer.reset();} else if (changethisMaxDurationReached) {
        changethisClock.add(changethisMaxDuration);
    } else {
        changethisClock.add(1.500000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var trialMaxDurationReached;
var half_len_balloon;
var size_balloon;
var n_pump;
var resp_old;
var resp_new;
var explode_list;
var listindex;
var _key_resp_1_allKeys;
var trialMaxDuration;
var trialStartWinParams;
var trialComponents;
function trialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    trialClock.reset();
    routineTimer.reset();
    trialMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_trial
    
            // add-on: list(s: string): string[]
            function list(s) {
                // if s is a string, we return a list of its characters
                if (typeof s === 'string')
                    return s.split('');
                else
                    // otherwise we return s:
                    return s;
            }
    
    half_len_balloon = half_len_balloon_begin;
    // condition.xlsx may contain quoted color strings like "\"blue\"".
    // Normalize to a plain color token to avoid PsychoJS color parsing errors.
    if (typeof color_balloon === 'string') {
        color_balloon = color_balloon.trim().replace(/^["']+|["']+$/g, '');
    }
    if (!color_balloon) {
        color_balloon = 'white';
    }
    size_balloon = [(2 * half_len_balloon), (2 * half_len_balloon)];
    n_pump = 0;
    resp_old = [];
    resp_new = [];
    explode_list = list(util.range(1, (explode_range + 1)));
    util.shuffle(explode_list);
    listindex = util.index(explode_list, 1);
    
    key_resp_1.keys = undefined;
    key_resp_1.rt = undefined;
    _key_resp_1_allKeys = [];
    text_last_balloon.setText(t_last_balloon);
    text_total_earn.setText(t_total_earn);
    psychoJS.experiment.addData('trial.started', globalClock.getTime());
    trialMaxDuration = null
    trialStartWinParams = {
        'color': psychoJS.window.color,
        'colorSpace': psychoJS.window.colorSpace,
        'backgroundImage': psychoJS.window.backgroundImage,
        'backgroundFit': psychoJS.window.backgroundFit,
    };
    psychoJS.window.color = (-1.0000, -1.0000, -1.0000);
    psychoJS.window.colorSpace = 'rgb';
    psychoJS.window.backgroundImage = '';
    psychoJS.window.backgroundFit = 'none';
    // keep track of which components have finished
    trialComponents = [];
    trialComponents.push(fix);
    trialComponents.push(key_resp_1);
    trialComponents.push(pump);
    trialComponents.push(collect);
    trialComponents.push(balloon);
    trialComponents.push(last_balloon);
    trialComponents.push(total_earn);
    trialComponents.push(text_last_balloon);
    trialComponents.push(text_total_earn);
    
    for (const thisComponent of trialComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var explode_or_not;
function trialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'trial' ---
    // get current time
    t = trialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from code_trial
    resp_new = key_resp_1.keys || [];
    if ((resp_new !== resp_old)) {
        if ((resp_new.slice((- 1))[0] === "j")) {
            n_pump += 1;
            if (((n_pump === (listindex + 1)) || (n_pump === len_max))) {
                explode_or_not = 1;
                continueRoutine = false;
            } else {
                half_len_balloon += len_per_pump;
                size_balloon = [(2 * half_len_balloon), (2 * half_len_balloon)];
                explode_or_not = 0;
            }
        } else {
            explode_or_not = 0;
            continueRoutine = false;
        }
    }
    resp_old = key_resp_1.keys;
    
    
    // *fix* updates
    if (t >= 0 && fix.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      fix.tStart = t;  // (not accounting for frame time here)
      fix.frameNStart = frameN;  // exact frame index
      
      fix.setAutoDraw(true);
    }
    
    
    // if fix is active this frame...
    if (fix.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + time_fix - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (fix.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      fix.tStop = t;  // not accounting for scr refresh
      fix.frameNStop = frameN;  // exact frame index
      // update status
      fix.status = PsychoJS.Status.FINISHED;
      fix.setAutoDraw(false);
    }
    
    
    // *key_resp_1* updates
    if (t >= time_fix && key_resp_1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      key_resp_1.tStart = t;  // (not accounting for frame time here)
      key_resp_1.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { key_resp_1.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { key_resp_1.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { key_resp_1.clearEvents(); });
    }
    
    // if key_resp_1 is active this frame...
    if (key_resp_1.status === PsychoJS.Status.STARTED) {
      let theseKeys = key_resp_1.getKeys({
        keyList: typeof ['f','j'] === 'string' ? [['f','j']] : ['f','j'], 
        waitRelease: false
      });
      _key_resp_1_allKeys = _key_resp_1_allKeys.concat(theseKeys);
      if (_key_resp_1_allKeys.length > 0) {
        key_resp_1.keys = _key_resp_1_allKeys.map((key) => key.name);  // storing all keys
        key_resp_1.rt = _key_resp_1_allKeys.map((key) => key.rt);
        key_resp_1.duration = _key_resp_1_allKeys.map((key) => key.duration);
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *pump* updates
    if (t >= time_fix && pump.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pump.tStart = t;  // (not accounting for frame time here)
      pump.frameNStart = frameN;  // exact frame index
      
      pump.setAutoDraw(true);
    }
    
    
    // if pump is active this frame...
    if (pump.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *collect* updates
    if (t >= time_fix && collect.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      collect.tStart = t;  // (not accounting for frame time here)
      collect.frameNStart = frameN;  // exact frame index
      
      collect.setAutoDraw(true);
    }
    
    
    // if collect is active this frame...
    if (collect.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *balloon* updates
    if (t >= time_fix && balloon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      balloon.setColor(new util.Color(color_balloon), false);
      balloon.setSize(size_balloon, false);
      // keep track of start time/frame for later
      balloon.tStart = t;  // (not accounting for frame time here)
      balloon.frameNStart = frameN;  // exact frame index
      
      balloon.setAutoDraw(true);
    }
    
    
    // if balloon is active this frame...
    if (balloon.status === PsychoJS.Status.STARTED) {
      // update params
      balloon.setColor(new util.Color(color_balloon), false);
      balloon.setSize(size_balloon, false);
    }
    
    
    // *last_balloon* updates
    if (t >= time_fix && last_balloon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      last_balloon.tStart = t;  // (not accounting for frame time here)
      last_balloon.frameNStart = frameN;  // exact frame index
      
      last_balloon.setAutoDraw(true);
    }
    
    
    // if last_balloon is active this frame...
    if (last_balloon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *total_earn* updates
    if (t >= time_fix && total_earn.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      total_earn.tStart = t;  // (not accounting for frame time here)
      total_earn.frameNStart = frameN;  // exact frame index
      
      total_earn.setAutoDraw(true);
    }
    
    
    // if total_earn is active this frame...
    if (total_earn.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_last_balloon* updates
    if (t >= time_fix && text_last_balloon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_last_balloon.tStart = t;  // (not accounting for frame time here)
      text_last_balloon.frameNStart = frameN;  // exact frame index
      
      text_last_balloon.setAutoDraw(true);
    }
    
    
    // if text_last_balloon is active this frame...
    if (text_last_balloon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *text_total_earn* updates
    if (t >= time_fix && text_total_earn.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      text_total_earn.tStart = t;  // (not accounting for frame time here)
      text_total_earn.frameNStart = frameN;  // exact frame index
      
      text_total_earn.setAutoDraw(true);
    }
    
    
    // if text_total_earn is active this frame...
    if (text_total_earn.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of trialComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function trialRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'trial' ---
    for (const thisComponent of trialComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('trial.stopped', globalClock.getTime());
    psychoJS.window.color = trialStartWinParams['color'];
    psychoJS.window.colorSpace = trialStartWinParams['colorSpace'];
    psychoJS.window.backgroundImage = trialStartWinParams['backgroundImage'];
    psychoJS.window.backgroundFit = trialStartWinParams['backgroundFit'];
    // Run 'End Routine' code from code_trial
    psychoJS.experiment.addData("color_balloon", color_balloon);
    psychoJS.experiment.addData("listindex", listindex);
    psychoJS.experiment.addData("n_pump", n_pump);
    psychoJS.experiment.addData("explode_or_not", explode_or_not);
    psychoJS.experiment.addData("total_money", money);
    if ((explode_or_not === 1)) {
        n_pump = 0;
    } else {
        money += (n_pump * 0.05);
    }
    t_last_balloon = `￥  ${util.pad(Number.parseFloat((n_pump * 0.05)).toFixed(2), 5)}`;
    t_total_earn = `￥  ${util.pad(Number.parseFloat(money).toFixed(2), 5)}`;
    
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(key_resp_1.corr, level);
    }
    psychoJS.experiment.addData('key_resp_1.keys', key_resp_1.keys);
    if (typeof key_resp_1.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('key_resp_1.rt', key_resp_1.rt);
        psychoJS.experiment.addData('key_resp_1.duration', key_resp_1.duration);
        routineTimer.reset();
        }
    
    key_resp_1.stop();
    // the Routine "trial" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var resultMaxDurationReached;
var maxDurationReached;
var resultMaxDuration;
var resultComponents;
function resultRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'result' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    resultClock.reset();
    routineTimer.reset();
    resultMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('result.started', globalClock.getTime());
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((explode_or_not == 0));
    maxDurationReached = false
    resultMaxDuration = null
    // keep track of which components have finished
    resultComponents = [];
    resultComponents.push(explode);
    
    for (const thisComponent of resultComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function resultRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'result' ---
    // get current time
    t = resultClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *explode* updates
    if (t >= 0 && explode.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      explode.setPos([0, (- 0.25)], false);
      explode.setSize(size_balloon, false);
      // keep track of start time/frame for later
      explode.tStart = t;  // (not accounting for frame time here)
      explode.frameNStart = frameN;  // exact frame index
      
      explode.setAutoDraw(true);
    }
    
    
    // if explode is active this frame...
    if (explode.status === PsychoJS.Status.STARTED) {
      // update params
      explode.setPos([0, (- 0.25)], false);
      explode.setSize(size_balloon, false);
    }
    
    frameRemains = time_explode - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if ((explode.status === PsychoJS.Status.STARTED || explode.status === PsychoJS.Status.FINISHED) && t >= frameRemains) {
      // keep track of stop time/frame for later
      explode.tStop = t;  // not accounting for scr refresh
      explode.frameNStop = frameN;  // exact frame index
      // update status
      explode.status = PsychoJS.Status.FINISHED;
      explode.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of resultComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function resultRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'result' ---
    for (const thisComponent of resultComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('result.stopped', globalClock.getTime());
    // the Routine "result" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var restMaxDurationReached;
var restMaxDuration;
var restComponents;
function restRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'rest' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    restClock.reset();
    routineTimer.reset();
    restMaxDurationReached = false;
    // update component parameters for each repeat
    psychoJS.experiment.addData('rest.started', globalClock.getTime());
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((block == 3));
    maxDurationReached = false
    restMaxDuration = null
    // keep track of which components have finished
    restComponents = [];
    restComponents.push(fix_rest);
    
    for (const thisComponent of restComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function restRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'rest' ---
    // get current time
    t = restClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *fix_rest* updates
    if (t >= 0 && fix_rest.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      fix_rest.tStart = t;  // (not accounting for frame time here)
      fix_rest.frameNStart = frameN;  // exact frame index
      
      fix_rest.setAutoDraw(true);
    }
    
    
    // if fix_rest is active this frame...
    if (fix_rest.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + time_fix_rest - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (fix_rest.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      fix_rest.tStop = t;  // not accounting for scr refresh
      fix_rest.frameNStop = frameN;  // exact frame index
      // update status
      fix_rest.status = PsychoJS.Status.FINISHED;
      fix_rest.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of restComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function restRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'rest' ---
    for (const thisComponent of restComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    psychoJS.experiment.addData('rest.stopped', globalClock.getTime());
    // the Routine "rest" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


function importConditions(currentLoop) {
  return async function () {
    psychoJS.importAttributes(currentLoop.getCurrentTrial());
    return Scheduler.Event.NEXT;
    };
}


async function quitPsychoJS(message, isCompleted) {
  // Check for and save orphaned data
  if (psychoJS.experiment.isEntryEmpty()) {
    psychoJS.experiment.nextEntry();
  }
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}
