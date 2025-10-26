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
    labware_slot = '4'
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
    coordinates = [(9.584277060931893, -5.994934229390692), (-20.143573333333336, -5.7015699999999905), (10.408608176100618, -5.7706393081761025), (15.633056444444444, -4.450785111111111), (-9.253945156695156, 0.3330304843304845), (1.383593291404612, 2.4183569182389952), (1.5697686666666666, 4.844780888888889), (-21.19982720306515, 5.943366091954037), (-8.875940996168566, 6.512666347381873), (-17.96849718309858, 6.625385524256669), (14.203012544802853, 6.599339068100361), (-16.34918305140961, 0.3768550414593695), (-19.1484981884058, 3.384363285024155), (-18.95324453507339, 0.4479367500453147), (-19.352556805555555, 5.838384243827164), (-18.923255896686157, -2.5959842267706295), (-14.146022485935296, 5.954853727144867), (2.68278656920078, 5.942862319688124), (-4.296645459770118, 1.8777265325670498), (-8.09000870147257, 4.6423231072438), (-13.533070647740248, 0.8063720753793459), (-9.066740800477886, 1.7305223118279582), (12.773052067762828, 3.641859516691597), (-2.3908460858585867, -3.9869292929292928), (-6.99125, 6.868969179894188), (-13.862158123123113, 3.0752262312312295), (-12.939738645475357, -5.002707860824731), (8.304660865430348, 5.370175376446349), (8.541643573307052, 2.3205801939513457), (8.748701396160568, 0.1929948322668251), (5.375342872628715, -2.0388935411020785), (3.4958600000000173, -4.266398888888899), (14.226506903147293, -3.652371961398014), (0.014796296296292939, -0.49988717948718076), (0.27033513250668745, 5.324228677364456), (12.085903523035247, -1.2481939024390263), (1.4726171669299615, -3.610857293312271), (-0.644373601532564, 2.2475931226053625), (-18.56868141903759, -5.717780019904002), (-6.453836257309946, 0.7594774853801166), (-3.4188533211456402, -0.7039818098720303), (-5.2816942618674885, 4.644738019474873), (-13.242216095184578, -1.8860786490537735), (8.605563804444445, -2.346126782222222), (10.938170950468553, 1.2055059571619815), (14.854717801672642, 5.069163381123056), (8.468285241217004, -5.065148285426132), (4.935723560910289, 3.918576238286492), (-9.79331878787877, -1.804125858585862)]
    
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
