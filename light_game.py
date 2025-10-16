def showLed():
    if sprite == -1:
        basic.show_leds("""
            # . . . .
            # . . . .
            # . . . .
            # . . . .
            # . . . .
            """)
    elif sprite == 0:
        basic.show_leds("""
            . . # . .
            . . # . .
            . . # . .
            . . # . .
            . . # . .
            """)
    elif sprite == 1:
        basic.show_leds("""
            . . . . #
            . . . . #
            . . . . #
            . . . . #
            . . . . #
            """)
def turn_off_light():
    pins.digital_write_pin(DigitalPin.P13, 0)
    pins.digital_write_pin(DigitalPin.P14, 0)
    pins.digital_write_pin(DigitalPin.P15, 0)
while 1:
    turn_off_light()
    if input.logo_is_pressed():
        time_out_time = 0
        sprite = 0
        deng2 = 0
        time_out = 0
        timer = 0
        times = 0
        score = 0
        difficulty = 0
        hit = 1
        difficulty = 0
        basic.show_string("A B")
        while difficulty == 0:
            if input.button_is_pressed(Button.A):
                difficulty = 1
            elif input.button_is_pressed(Button.B):
                difficulty = 2
        if difficulty == 1:
            time_out_time = 9000
            basic.show_string("Easy")
        elif difficulty == 2:
            time_out_time = 6000
            basic.show_string("Hard")
        basic.show_string("123 Go")
        while 1:
            if hit == 1 or time_out == 1:
                times += 1
                hit = 0
                time_out = 0
                timer = input.running_time()
                turn_off_light()
                deng2 = randint(-1, 1)
                if deng2 == -1:
                    pins.digital_write_pin(DigitalPin.P13, 1)
                elif deng2 == 0:
                    pins.digital_write_pin(DigitalPin.P14, 1)
                elif deng2 == 1:
                    pins.digital_write_pin(DigitalPin.P15, 1)
            if Joystick.rocker(AnalogPin.P2,
                AnalogPin.P1,
                AnalogPin.P0,
                Joystick.enRocker.LEFT):
                sprite += -1
                if sprite > -1:
                    sprite += 0
            if Joystick.rocker(AnalogPin.P2,
                AnalogPin.P1,
                AnalogPin.P0,
                Joystick.enRocker.RIGHT):
                if sprite < 1:
                    sprite += 1
            showLed()
            if Joystick.rocker(AnalogPin.P2,
                AnalogPin.P1,
                AnalogPin.P0,
                Joystick.enRocker.PRESS):
                basic.show_leds("""
                    . . . . .
                    . . . . .
                    # # # # #
                    . . . . .
                    . . . . .
                    """)
                if sprite == deng2:
                    if deng2 == -1:
                        pins.digital_write_pin(DigitalPin.P13, 0)
                    elif deng2 == 0:
                        pins.digital_write_pin(DigitalPin.P14, 0)
                    elif deng2 == 1:
                        pins.digital_write_pin(DigitalPin.P15, 0)
                    hit = 1
                    score += 1
            currentTimeStamp = input.running_time()
            if currentTimeStamp - timer > time_out_time:
                time_out = 1
            if times > 10:
                basic.show_number(score)
                break
            if input.button_is_pressed(Button.AB):
                break