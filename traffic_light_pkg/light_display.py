import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class LightDisplay(Node):
    """
    Nœud ROS2 qui reçoit l'état du feu tricolore
    et l'affiche avec un message formaté dans le terminal.
    """

    # Mapping état -> affichage coloré en ASCII
    DISPLAY = {
        'ROUGE': (
            '╔══════════════════════╗\n'
            '║   🔴  F E U  R O U G E  ║\n'
            '║   Arrêtez immédiatement  ║\n'
            '╚══════════════════════╝'
        ),
        'ORANGE': (
            '╔══════════════════════╗\n'
            '║  🟠  F E U  O R A N G E  ║\n'
            '║  Préparez-vous à arrêter  ║\n'
            '╚══════════════════════╝'
        ),
        'VERT': (
            '╔══════════════════════╗\n'
            '║   🟢  F E U  V E R T    ║\n'
            '║   Vous pouvez avancer    ║\n'
            '╚══════════════════════╝'
        ),
    }

    def __init__(self):
        super().__init__('light_display')

        # S'abonner au topic /traffic_light_state
        self.subscription = self.create_subscription(
            String,
            '/traffic_light_state',
            self.listener_callback,
            10
        )

        # Mémoriser le dernier état reçu (éviter les répétitions à l'affichage)
        self.last_state = None

        self.get_logger().info('=== Traffic Light Display démarré — en attente... ===')

    def listener_callback(self, msg: String):
        """Appelée à chaque message reçu sur le topic."""
        state = msg.data

        # Afficher uniquement si l'état a changé
        if state != self.last_state:
            display_msg = self.DISPLAY.get(state, f'État inconnu : {state}')
            self.get_logger().info(f'\n{display_msg}')
            self.last_state = state


def main(args=None):
    rclpy.init(args=args)
    node = LightDisplay()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
