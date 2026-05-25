class Infra:
    """
    Represents an electrical infrastructure (line/connection).
    """

    def __init__(
        self,
        infra_id: str,
        state: str,
        length: float,
        infra_type: str,
        nbhouses: int,
    ):
        """
        Initialize an Infra object.

        Parameters
        ----------
        infra_id : str
            Unique identifier
        state : str
            State of infrastructure (e.g., 'damaged', 'new', 'existing')
        length : float
            Length of the infrastructure (meters)
        infra_type : str
            Type of infrastructure (e.g., 'line', 'cable')
        nbhouses : int
            Number of houses benefiting from this infra (for mutualization)
        """
        self.infra_id = infra_id
        self.state = state
        self.length = length
        self.infra_type = infra_type
        self.nbhouses = nbhouses

    def compute_cost(self, cost_per_meter: float):
        """
        Compute cost of this infrastructure.

        Parameters
        ----------
        cost_per_meter : float

        Returns
        -------
        float
        """
        return self.length * cost_per_meter

    def cost_per_house(self, cost_per_meter: float):
        """
        Cost efficiency metric: cost divided by number of houses.
        """
        if self.nbhouses == 0:
            return float("inf")
        return self.compute_cost(cost_per_meter) / self.nbhouses

    def __repr__(self):
        return (
            f"Infra(id={self.infra_id}, "
            f"type={self.infra_type}, "
            f"length={self.length}, "
            f"state={self.state})"
        )
