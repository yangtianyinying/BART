#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.1.1),
    on 四月 27, 2026, at 14:51
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# Run 'Before Experiment' code from code_safe
balloon = ""
last_balloon = ""
explode = False
total_earn = 0
text_last_balloon = ""
text_total_earn = ""
# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.1.1'
expName = 'BART'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '001',
    'short name': '',
    'age': '',
    'gender': ["prefer not to say",'male','female','others'],
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='E:\\PsychoPy_test\\BART\\BART_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color='black', colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = 'black'
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "safe" ---
    
    # --- Initialize components for Routine "changethis" ---
    # Run 'Begin Experiment' code from code_changeme
    ##
    ##
    ##
    ## 可以对以下参数做修改以做全局调整
    ## 每个trial开始时注视点呈现时间（单位：秒）
    time_fix = 1
    ## 每次爆炸后爆炸效果呈现时间（单位：秒）
    time_explode = 1
    ## 每个block后注视点呈现时间（单位：秒）
    time_fix_rest = 1
    ## 每次按键时气球往四周的涨幅（单位：屏幕高度百分比）
    len_per_pump = 0.015
    ## 初始气球周围距中心的距离（单位：屏幕高度百分比）
    half_len_balloon_begin= 0.02
    ##
    ##
    ##
    money = 0
    block = 0
    len_max = int(0.375/len_per_pump)
    t_last_balloon = f"￥  {0.0:05.2f}"
    t_total_earn = f"￥  {money:05.2f}"
    
    text_start = visual.TextStim(win=win, name='text_start',
        text='',
        font='Times New Roman',
        pos=(0, 0), draggable=False, height=0.1, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "trial" ---
    fix = visual.ShapeStim(
        win=win, name='fix', vertices='cross',
        size=(0.05,0.05),
        ori=0.0, pos=(0,0), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor=(1.0000, 1.0000, 1.0000),
        opacity=None, depth=-1.0, interpolate=True)
    key_resp_1 = keyboard.Keyboard(deviceName='defaultKeyboard')
    pump = visual.ImageStim(
        win=win,
        name='pump', 
        image='pump.png', mask=None, anchor='bottom-center',
        ori=0.0, pos=(0,-0.45), draggable=False, size=(0.3,0.2),
        color='white', colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    collect = visual.ImageStim(
        win=win,
        name='collect', 
        image='collect.png', mask=None, anchor='bottom-left',
        ori=0.0, pos=(-0.5,-0.45), draggable=False, size=(0.3,0.18),
        color='white', colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    balloon = visual.ImageStim(
        win=win,
        name='balloon', 
        image='balloon.png', mask=None, anchor='bottom-center',
        ori=0.0, pos=(0,-0.25), draggable=False, size=1.0,
        color='white', colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-5.0)
    last_balloon = visual.ImageStim(
        win=win,
        name='last_balloon', 
        image='last_balloon.png', mask=None, anchor='center',
        ori=0.0, pos=(0.375,-0.4), draggable=False, size=(0.235,0.1),
        color='white', colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-6.0)
    total_earn = visual.ImageStim(
        win=win,
        name='total_earn', 
        image='total_earn.png', mask=None, anchor='center',
        ori=0.0, pos=(0.375,-0.20), draggable=False, size=(0.235,0.1),
        color='white', colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    text_last_balloon = visual.TextStim(win=win, name='text_last_balloon',
        text='',
        font='Times New Roman',
        pos=(0.42,-0.4), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='black', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-8.0);
    text_total_earn = visual.TextStim(win=win, name='text_total_earn',
        text='',
        font='Times New Roman',
        pos=(0.42,-0.20), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='black', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-9.0);
    
    # --- Initialize components for Routine "result" ---
    explode = visual.ImageStim(
        win=win,
        name='explode', 
        image='explode.png', mask=None, anchor='bottom-center',
        ori=0.0, pos=[0,0], draggable=False, size=1.0,
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    
    # --- Initialize components for Routine "rest" ---
    # Run 'Begin Experiment' code from code_rest
    
    
    fix_rest = visual.ShapeStim(
        win=win, name='fix_rest', vertices='cross',
        size=(0.05,0.05),
        ori=0.0, pos=(0,0), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor='white',
        opacity=None, depth=-1.0, interpolate=True)
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "safe" ---
    # create an object to store info about Routine safe
    safe = data.Routine(
        name='safe',
        components=[],
    )
    safe.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for safe
    safe.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    safe.tStart = globalClock.getTime(format='float')
    safe.status = STARTED
    thisExp.addData('safe.started', safe.tStart)
    safe.maxDuration = 0.5
    # keep track of which components have finished
    safeComponents = safe.components
    for thisComponent in safe.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "safe" ---
    thisExp.currentRoutine = safe
    safe.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 0.5:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # is it time to end the Routine? (based on local clock)
        if tThisFlip > safe.maxDuration-frameTolerance:
            safe.maxDurationReached = True
            continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=safe,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            safe.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if safe.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in safe.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "safe" ---
    for thisComponent in safe.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for safe
    safe.tStop = globalClock.getTime(format='float')
    safe.tStopRefresh = tThisFlipGlobal
    thisExp.addData('safe.stopped', safe.tStop)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if safe.maxDurationReached:
        routineTimer.addTime(-safe.maxDuration)
    elif safe.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-0.500000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    blocks = data.TrialHandler2(
        name='blocks',
        nReps=3, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(blocks)  # add the loop to the experiment
    thisBlock = blocks.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisBlock.rgb)
    if thisBlock != None:
        for paramName in thisBlock:
            globals()[paramName] = thisBlock[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisBlock in blocks:
        blocks.status = STARTED
        if hasattr(thisBlock, 'status'):
            thisBlock.status = STARTED
        currentLoop = blocks
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisBlock.rgb)
        if thisBlock != None:
            for paramName in thisBlock:
                globals()[paramName] = thisBlock[paramName]
        
        # --- Prepare to start Routine "changethis" ---
        # create an object to store info about Routine changethis
        changethis = data.Routine(
            name='changethis',
            components=[text_start],
        )
        changethis.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code_changeme
        block += 1
        t_start=f'block {block}/3'
        text_start.setText(t_start)
        # store start times for changethis
        changethis.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        changethis.tStart = globalClock.getTime(format='float')
        changethis.status = STARTED
        thisExp.addData('changethis.started', changethis.tStart)
        changethis.maxDuration = None
        # keep track of which components have finished
        changethisComponents = changethis.components
        for thisComponent in changethis.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "changethis" ---
        thisExp.currentRoutine = changethis
        changethis.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.5:
            # if trial has changed, end Routine now
            if hasattr(thisBlock, 'status') and thisBlock.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *text_start* updates
            
            # if text_start is starting this frame...
            if text_start.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                text_start.frameNStart = frameN  # exact frame index
                text_start.tStart = t  # local t and not account for scr refresh
                text_start.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(text_start, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_start.started')
                # update status
                text_start.status = STARTED
                text_start.setAutoDraw(True)
            
            # if text_start is active this frame...
            if text_start.status == STARTED:
                # update params
                pass
            
            # if text_start is stopping this frame...
            if text_start.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > text_start.tStartRefresh + 1.5-frameTolerance:
                    # keep track of stop time/frame for later
                    text_start.tStop = t  # not accounting for scr refresh
                    text_start.tStopRefresh = tThisFlipGlobal  # on global time
                    text_start.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_start.stopped')
                    # update status
                    text_start.status = FINISHED
                    text_start.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=changethis,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                changethis.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if changethis.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in changethis.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "changethis" ---
        for thisComponent in changethis.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for changethis
        changethis.tStop = globalClock.getTime(format='float')
        changethis.tStopRefresh = tThisFlipGlobal
        thisExp.addData('changethis.stopped', changethis.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if changethis.maxDurationReached:
            routineTimer.addTime(-changethis.maxDuration)
        elif changethis.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.500000)
        
        # set up handler to look after randomisation of conditions etc
        trials = data.TrialHandler2(
            name='trials',
            nReps=1, 
            method='fullRandom', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('condition.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(trials)  # add the loop to the experiment
        thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisTrial in trials:
            trials.status = STARTED
            if hasattr(thisTrial, 'status'):
                thisTrial.status = STARTED
            currentLoop = trials
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
            if thisTrial != None:
                for paramName in thisTrial:
                    globals()[paramName] = thisTrial[paramName]
            
            # --- Prepare to start Routine "trial" ---
            # create an object to store info about Routine trial
            trial = data.Routine(
                name='trial',
                components=[fix, key_resp_1, pump, collect, balloon, last_balloon, total_earn, text_last_balloon, text_total_earn],
            )
            trial.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from code_trial
            half_len_balloon = half_len_balloon_begin
            size_balloon = (2*half_len_balloon,2*half_len_balloon)
            n_pump = 0
            resp_old=[]
            resp_new=[]
            
            explode_list = list(range(1, explode_range + 1))
            np.random.shuffle(explode_list)
            listindex = explode_list.index(1)
            
            
            # create starting attributes for key_resp_1
            key_resp_1.keys = []
            key_resp_1.rt = []
            _key_resp_1_allKeys = []
            text_last_balloon.setText(t_last_balloon)
            text_total_earn.setText(t_total_earn)
            # store start times for trial
            trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            trial.tStart = globalClock.getTime(format='float')
            trial.status = STARTED
            thisExp.addData('trial.started', trial.tStart)
            trial.maxDuration = None
            win.color = (-1.0000, -1.0000, -1.0000)
            win.colorSpace = 'rgb'
            win.backgroundImage = ''
            win.backgroundFit = 'none'
            # keep track of which components have finished
            trialComponents = trial.components
            for thisComponent in trial.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "trial" ---
            thisExp.currentRoutine = trial
            trial.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from code_trial
                resp_new = key_resp_1.keys
                if resp_new != resp_old:
                    if resp_new[-1] =='j':
                        n_pump += 1
                        if n_pump == listindex+1 or n_pump == len_max:
                            explode_or_not = 1
                            continueRoutine = False
                        else:
                            half_len_balloon += len_per_pump
                            size_balloon = (2*half_len_balloon,2*half_len_balloon)
                            explode_or_not = 0
                    else:
                        explode_or_not = 0
                        continueRoutine = False
                resp_old=key_resp_1.keys
                
                
                
                
                # *fix* updates
                
                # if fix is starting this frame...
                if fix.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    fix.frameNStart = frameN  # exact frame index
                    fix.tStart = t  # local t and not account for scr refresh
                    fix.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(fix, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix.started')
                    # update status
                    fix.status = STARTED
                    fix.setAutoDraw(True)
                
                # if fix is active this frame...
                if fix.status == STARTED:
                    # update params
                    pass
                
                # if fix is stopping this frame...
                if fix.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > fix.tStartRefresh + time_fix-frameTolerance:
                        # keep track of stop time/frame for later
                        fix.tStop = t  # not accounting for scr refresh
                        fix.tStopRefresh = tThisFlipGlobal  # on global time
                        fix.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'fix.stopped')
                        # update status
                        fix.status = FINISHED
                        fix.setAutoDraw(False)
                
                # *key_resp_1* updates
                waitOnFlip = False
                
                # if key_resp_1 is starting this frame...
                if key_resp_1.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp_1.frameNStart = frameN  # exact frame index
                    key_resp_1.tStart = t  # local t and not account for scr refresh
                    key_resp_1.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp_1, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_1.started')
                    # update status
                    key_resp_1.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp_1.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp_1.clearEvents, eventType='keyboard')  # clear events on next screen flip
                
                # if key_resp_1 is stopping this frame...
                if key_resp_1.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > key_resp_1.tStartRefresh + 0-frameTolerance:
                        # keep track of stop time/frame for later
                        key_resp_1.tStop = t  # not accounting for scr refresh
                        key_resp_1.tStopRefresh = tThisFlipGlobal  # on global time
                        key_resp_1.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'key_resp_1.stopped')
                        # update status
                        key_resp_1.status = FINISHED
                        key_resp_1.status = FINISHED
                if key_resp_1.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp_1.getKeys(keyList=None, ignoreKeys=["escape"], waitRelease=False)
                    _key_resp_1_allKeys.extend(theseKeys)
                    if len(_key_resp_1_allKeys):
                        key_resp_1.keys = [key.name for key in _key_resp_1_allKeys]  # storing all keys
                        key_resp_1.rt = [key.rt for key in _key_resp_1_allKeys]
                        key_resp_1.duration = [key.duration for key in _key_resp_1_allKeys]
                
                # *pump* updates
                
                # if pump is starting this frame...
                if pump.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    pump.frameNStart = frameN  # exact frame index
                    pump.tStart = t  # local t and not account for scr refresh
                    pump.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(pump, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'pump.started')
                    # update status
                    pump.status = STARTED
                    pump.setAutoDraw(True)
                
                # if pump is active this frame...
                if pump.status == STARTED:
                    # update params
                    pass
                
                # *collect* updates
                
                # if collect is starting this frame...
                if collect.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    collect.frameNStart = frameN  # exact frame index
                    collect.tStart = t  # local t and not account for scr refresh
                    collect.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(collect, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'collect.started')
                    # update status
                    collect.status = STARTED
                    collect.setAutoDraw(True)
                
                # if collect is active this frame...
                if collect.status == STARTED:
                    # update params
                    pass
                
                # *balloon* updates
                
                # if balloon is starting this frame...
                if balloon.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    balloon.frameNStart = frameN  # exact frame index
                    balloon.tStart = t  # local t and not account for scr refresh
                    balloon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(balloon, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'balloon.started')
                    # update status
                    balloon.status = STARTED
                    balloon.setAutoDraw(True)
                
                # if balloon is active this frame...
                if balloon.status == STARTED:
                    # update params
                    balloon.setColor(color_balloon, colorSpace='rgb', log=False)
                    balloon.setSize(size_balloon, log=False)
                
                # *last_balloon* updates
                
                # if last_balloon is starting this frame...
                if last_balloon.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    last_balloon.frameNStart = frameN  # exact frame index
                    last_balloon.tStart = t  # local t and not account for scr refresh
                    last_balloon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(last_balloon, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'last_balloon.started')
                    # update status
                    last_balloon.status = STARTED
                    last_balloon.setAutoDraw(True)
                
                # if last_balloon is active this frame...
                if last_balloon.status == STARTED:
                    # update params
                    pass
                
                # *total_earn* updates
                
                # if total_earn is starting this frame...
                if total_earn.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    total_earn.frameNStart = frameN  # exact frame index
                    total_earn.tStart = t  # local t and not account for scr refresh
                    total_earn.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(total_earn, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'total_earn.started')
                    # update status
                    total_earn.status = STARTED
                    total_earn.setAutoDraw(True)
                
                # if total_earn is active this frame...
                if total_earn.status == STARTED:
                    # update params
                    pass
                
                # *text_last_balloon* updates
                
                # if text_last_balloon is starting this frame...
                if text_last_balloon.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    text_last_balloon.frameNStart = frameN  # exact frame index
                    text_last_balloon.tStart = t  # local t and not account for scr refresh
                    text_last_balloon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(text_last_balloon, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_last_balloon.started')
                    # update status
                    text_last_balloon.status = STARTED
                    text_last_balloon.setAutoDraw(True)
                
                # if text_last_balloon is active this frame...
                if text_last_balloon.status == STARTED:
                    # update params
                    pass
                
                # *text_total_earn* updates
                
                # if text_total_earn is starting this frame...
                if text_total_earn.status == NOT_STARTED and tThisFlip >= time_fix-frameTolerance:
                    # keep track of start time/frame for later
                    text_total_earn.frameNStart = frameN  # exact frame index
                    text_total_earn.tStart = t  # local t and not account for scr refresh
                    text_total_earn.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(text_total_earn, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'text_total_earn.started')
                    # update status
                    text_total_earn.status = STARTED
                    text_total_earn.setAutoDraw(True)
                
                # if text_total_earn is active this frame...
                if text_total_earn.status == STARTED:
                    # update params
                    pass
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=trial,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    trial.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if trial.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in trial.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "trial" ---
            for thisComponent in trial.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for trial
            trial.tStop = globalClock.getTime(format='float')
            trial.tStopRefresh = tThisFlipGlobal
            thisExp.addData('trial.stopped', trial.tStop)
            setupWindow(expInfo=expInfo, win=win)
            # Run 'End Routine' code from code_trial
            thisExp.addData("color_balloon",color_balloon)
            thisExp.addData("listindex",listindex)
            thisExp.addData("n_pump",n_pump)
            thisExp.addData("explode_or_not",explode_or_not)
            thisExp.addData("total_money",money)
            
            
            if explode_or_not == 1:
                n_pump = 0
            else:
                money += n_pump*0.05
            t_last_balloon = f"￥  {(n_pump*0.05):05.2f}"
            t_total_earn = f"￥  {money:05.2f}"
            # check responses
            if key_resp_1.keys in ['', [], None]:  # No response was made
                key_resp_1.keys = None
            trials.addData('key_resp_1.keys',key_resp_1.keys)
            if key_resp_1.keys != None:  # we had a response
                trials.addData('key_resp_1.rt', key_resp_1.rt)
                trials.addData('key_resp_1.duration', key_resp_1.duration)
            # the Routine "trial" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "result" ---
            # create an object to store info about Routine result
            result = data.Routine(
                name='result',
                components=[explode],
            )
            result.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for result
            result.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            result.tStart = globalClock.getTime(format='float')
            result.status = STARTED
            thisExp.addData('result.started', result.tStart)
            result.maxDuration = None
            # skip Routine result if its 'Skip if' condition is True
            result.skipped = continueRoutine and not (explode_or_not == 0)
            continueRoutine = result.skipped
            # keep track of which components have finished
            resultComponents = result.components
            for thisComponent in result.components:
                thisComponent.tStart = None
                thisComponent.tStop = None
                thisComponent.tStartRefresh = None
                thisComponent.tStopRefresh = None
                if hasattr(thisComponent, 'status'):
                    thisComponent.status = NOT_STARTED
            # reset timers
            t = 0
            _timeToFirstFrame = win.getFutureFlipTime(clock="now")
            frameN = -1
            
            # --- Run Routine "result" ---
            thisExp.currentRoutine = result
            result.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *explode* updates
                
                # if explode is starting this frame...
                if explode.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    explode.frameNStart = frameN  # exact frame index
                    explode.tStart = t  # local t and not account for scr refresh
                    explode.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(explode, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'explode.started')
                    # update status
                    explode.status = STARTED
                    explode.setAutoDraw(True)
                
                # if explode is active this frame...
                if explode.status == STARTED:
                    # update params
                    explode.setPos((0,-0.25), log=False)
                    explode.setSize(size_balloon, log=False)
                
                # if explode is stopping this frame...
                if explode.status == STARTED:
                    # is it time to stop? (based on local clock)
                    if tThisFlip > time_explode-frameTolerance:
                        # keep track of stop time/frame for later
                        explode.tStop = t  # not accounting for scr refresh
                        explode.tStopRefresh = tThisFlipGlobal  # on global time
                        explode.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'explode.stopped')
                        # update status
                        explode.status = FINISHED
                        explode.setAutoDraw(False)
                
                # check for quit (typically the Esc key)
                if defaultKeyboard.getKeys(keyList=["escape"]):
                    thisExp.status = FINISHED
                if thisExp.status == FINISHED or endExpNow:
                    endExperiment(thisExp, win=win)
                    return
                # pause experiment here if requested
                if thisExp.status == PAUSED:
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[routineTimer, globalClock], 
                        currentRoutine=result,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    result.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if result.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in result.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "result" ---
            for thisComponent in result.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for result
            result.tStop = globalClock.getTime(format='float')
            result.tStopRefresh = tThisFlipGlobal
            thisExp.addData('result.stopped', result.tStop)
            # the Routine "result" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisTrial as finished
            if hasattr(thisTrial, 'status'):
                thisTrial.status = FINISHED
            # if awaiting a pause, pause now
            if trials.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                trials.status = STARTED
            thisExp.nextEntry()
            
        # completed 1 repeats of 'trials'
        trials.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "rest" ---
        # create an object to store info about Routine rest
        rest = data.Routine(
            name='rest',
            components=[fix_rest],
        )
        rest.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for rest
        rest.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        rest.tStart = globalClock.getTime(format='float')
        rest.status = STARTED
        thisExp.addData('rest.started', rest.tStart)
        rest.maxDuration = None
        # skip Routine rest if its 'Skip if' condition is True
        rest.skipped = continueRoutine and not (block == 3)
        continueRoutine = rest.skipped
        # keep track of which components have finished
        restComponents = rest.components
        for thisComponent in rest.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "rest" ---
        thisExp.currentRoutine = rest
        rest.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock, 'status') and thisBlock.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fix_rest* updates
            
            # if fix_rest is starting this frame...
            if fix_rest.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                fix_rest.frameNStart = frameN  # exact frame index
                fix_rest.tStart = t  # local t and not account for scr refresh
                fix_rest.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fix_rest, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fix_rest.started')
                # update status
                fix_rest.status = STARTED
                fix_rest.setAutoDraw(True)
            
            # if fix_rest is active this frame...
            if fix_rest.status == STARTED:
                # update params
                pass
            
            # if fix_rest is stopping this frame...
            if fix_rest.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fix_rest.tStartRefresh + time_fix_rest-frameTolerance:
                    # keep track of stop time/frame for later
                    fix_rest.tStop = t  # not accounting for scr refresh
                    fix_rest.tStopRefresh = tThisFlipGlobal  # on global time
                    fix_rest.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix_rest.stopped')
                    # update status
                    fix_rest.status = FINISHED
                    fix_rest.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=rest,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                rest.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if rest.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in rest.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "rest" ---
        for thisComponent in rest.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for rest
        rest.tStop = globalClock.getTime(format='float')
        rest.tStopRefresh = tThisFlipGlobal
        thisExp.addData('rest.stopped', rest.tStop)
        # the Routine "rest" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisBlock as finished
        if hasattr(thisBlock, 'status'):
            thisBlock.status = FINISHED
        # if awaiting a pause, pause now
        if blocks.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            blocks.status = STARTED
        thisExp.nextEntry()
        
    # completed 3 repeats of 'blocks'
    blocks.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
