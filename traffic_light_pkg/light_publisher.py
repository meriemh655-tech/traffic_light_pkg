import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class LightPublisher(Node):
    """
    Nœud ROS2 qui simule un feu tricolore.
    Publie l'état du feu (ROUGE, ORANGE, VERT) toutes les secondes
    en cyclant entre les trois états.
    """

    STATES = [
        ('ROUGE',  '🔴 ROUGE  - Arrêtez !'),
        ('ORANGE', '🟠 ORANGE - Attention !'),
        ('VERT',   '🟢 VERT   - Avancez !'),
    ]

    # Durée de chaque état en secondes
    DURATIONS = {
        'ROUGE':  3,
        'ORANGE': 1,
        'VERT':   3,
    }

    def __init__(self):
        super().__init__('light_publisher')

        # Créer le publisher sur le topic /traffic_light_state
        self.publisher_ = self.create_publisher(String, '/traffic_light_state', 10)

        # Timer appelé chaque seconde
        self.timer = self.create_timer(1.0, self.timer_callback)

        # Index de l'état actuel dans STATES
        self.state_index = 0
        # Compteur de secondes passées dans l'état actuel
        self.tick = 0

        self.get_logger().info('=== Traffic Light Publisher démarré ===')

    def timer_callback(self):
        """Appelée chaque seconde. Gère la durée de chaque état."""
        state_name, state_msg = self.STATES[self.state_index]
        duration = self.DURATIONS[state_name]

        # Publier l'état actuel
        msg = String()
        msg.data = state_name
        self.publisher_.publish(msg)

        self.get_logger().info(f'Publié : {state_msg}  [{self.tick + 1}/{duration}s]')

        self.tick += 1
        # Passer à l'état suivant si la durée est écoulée
        if self.tick >= duration:
            self.tick = 0
            self.state_index = (self.state_index + 1) % len(self.STATES)


def main(args=None):
    rclpy.init(args=args)
    node = LightPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
