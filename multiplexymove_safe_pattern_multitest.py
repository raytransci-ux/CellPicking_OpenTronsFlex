from opentrons import protocol_api
from opentrons import types

metadata = {
    'protocolName': 'Move Pipette to A1 - Safe Pattern',
    'author': 'Cypher AI',
    'description': 'Move pipette to A1 of custom petri dish labware on Opentrons Flex with safe movement pattern',
}

requirements = {"robotType": "Flex", "apiLevel": "2.19"}

def run(protocol: protocol_api.ProtocolContext):
    pipette_mount = 'right'
    pick_up_tip = True
    trash = protocol.load_trash_bin("A3")
    labware_slot = '1'
    labware_type = '70mmpetridishwithlighttable_1_wellplate_250ul'
    
    # Load pipette
    pipette = protocol.load_instrument('flex_8channel_1000', pipette_mount)
    
    # Pick up tip if requested
    if pick_up_tip:
        tiprack = protocol.load_labware('opentrons_flex_96_tiprack_1000ul', '6')
        pipette.pick_up_tip(tiprack['H8'])
    
    # Load labware
    labware = protocol.load_labware(labware_type, labware_slot, label="Petri Dish")
    
    # Define coordinates relative to well center
    coordinates = [ (14.85358, 15.35695), (-0.452932971, 4.980753623), (12.68187072, 3.592284221), (-5.422408228, -8.961905063), (-19.43683913, -9.344863043), (-12.84584483, -16.31516379), (-16.09414286, -1.38125), (-8.703622007, 18.26178478), (7.012204348, 14.08313261), (14.51267438, 16.94776698), (-1.114754725, 7.687416067), (5.224666667, 13.682875), (-17.79487793, -7.597294314), (7.770508065, 15.78141532), (5.36983033, 15.77813138), (11.49606375, -8.439162351), (3.43315, 15.161195), (19.21529217, -7.351975217), (13.48562281, 5.996915692), (2.177098315, -21.23147191), (-13.41381731, 10.09726442), (13.18766034, -16.78414662), (-5.016897459, -25.17589701), (-3.161775779, -9.020956235), ]
    
    # Define heights
    retract_height = 20.0  # Safe height for horizontal movements
    working_height = -8.0   # Working height above dish surface
    
    # Get well A1 location
    well = labware['A1']
    
    # Safe movement pattern for each coordinate
    for x, y in coordinates:
        # Step 1: Move horizontally to XY coordinate at safe (retracted) height
        safe_location = well.top().move(types.Point(x=x, y=y, z=retract_height))
        pipette.move_to(safe_location)
        
        # Step 2: Descend vertically to working height at this XY position
        working_location = well.top().move(types.Point(x=x, y=y, z=working_height))
        pipette.move_to(working_location)
        
        # Step 3: Retract vertically back to safe height at this XY position
        pipette.move_to(safe_location)
    
    # Return to home or drop tip
    if pick_up_tip:
        pipette.drop_tip()
