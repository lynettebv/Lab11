#!/usr/bin/env python3
from mindmap_leaf import MindMapLeaf
from mindmap_composite import MindMapComposite

def main():
    if __name__ == "__main__":
        # Root of the mindmap
        root = MindMapComposite( "Walking My Dog", "circle" )

        characters = MindMapComposite( "Characters", "oval" )
        characters.add( MindMapLeaf( "A Super Excited Azul", "plain" ) )
        characters.add( MindMapLeaf( "Me", "plain" ) )
        characters.add( MindMapLeaf( "The Neighborhood Cats", "plain" ) )
        characters.add( MindMapLeaf( "Kids Playing at the Park", "plain" ) )
        characters.add( MindMapLeaf( "Barking Dogs", "plain" ) )
        root.add( characters )

        snacks_my_dog_cannot_resist = MindMapComposite( "Snacks My Dog CANNOT Resist", "square" )
        snacks_my_dog_cannot_resist.add( MindMapLeaf( "POOP... how do I get her to stop?", "plain" ) )
        snacks_my_dog_cannot_resist.add( MindMapLeaf( "Cats that I refuse to let her catch", "plain" ) )
        snacks_my_dog_cannot_resist.add( MindMapLeaf( "Grass", "plain" ) )
        root.add( snacks_my_dog_cannot_resist )

        themes = MindMapComposite( "Themes", "cloud" )
        themes.add( MindMapLeaf( "Control vs. Freedom", "plain" ) )
        themes.add( MindMapLeaf( "Physical Exercise and Bonding", "plain" ) )
        themes.add( MindMapLeaf( "Connection Between Human and Animal", "plain" ) )
        themes.add( MindMapLeaf( "Frustration and Love", "plain" ) )
        root.add( themes )

        setting = MindMapComposite( "Setting", "hexagon" )
        setting.add( MindMapLeaf( "Highland Park", "plain" ) )
        setting.add( MindMapLeaf( "Fort Humboldt", "plain" ) )
        setting.add( MindMapLeaf( "The alley behind my house", "plain" ) )
        setting.add( MindMapLeaf( "Eureka roads", "plain" ) )
        root.add( setting )

        conflicts = MindMapComposite( "Major Conflicts", "bang" )
        conflicts.add( MindMapLeaf( "My dog pulling on her leash", "plain" ) )
        conflicts.add( MindMapLeaf( "My dog jumping on people who want to pet her", "plain" ) )
        conflicts.add( MindMapLeaf( "My dog barking at random men who don't pass the vibe check", "plain" ) )
        root.add( conflicts )

        dialogue = MindMapComposite( "Dialogue Highlights", "oval" )
        dialogue.add( MindMapLeaf( "“Down!”", "plain" ) )
        dialogue.add( MindMapLeaf( "“Stay!”", "plain" ) )
        dialogue.add( MindMapLeaf( "“Come!”", "plain" ) )
        root.add( dialogue )

        stats = MindMapComposite( "Walk Stats", "square" )
        stats.add( MindMapLeaf( "3 miles", "plain" ) )
        stats.add( MindMapLeaf( "2 people jumped on", "plain" ) )
        stats.add( MindMapLeaf( "1 man barked at", "plain" ) )
        stats.add( MindMapLeaf( "45 minutes", "plain" ) )
        root.add( stats )

        root.display()


if __name__ == "__main__":
    main()