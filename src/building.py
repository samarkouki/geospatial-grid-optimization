class Building:
    """
    Represents a building that needs to be connected to the electrical grid.
    """

    def __init__(self, building_id: str, nb_houses: int, list_infra: list = None):
        """
        Initialize a Building object.

        Parameters
        ----------
        building_id : str
            Unique identifier of the building
        nb_houses : int
            Number of houses (or connections) in the building
        list_infra : list, optional
            List of infrastructure objects connected to the building
        """
        self.building_id = building_id
        self.nb_houses = nb_houses
        self.list_infra = list_infra if list_infra is not None else []

    def add_infra(self, infra):
        """
        Add an infrastructure to the building.

        Parameters
        ----------
        infra : Infra
        """
        self.list_infra.append(infra)

    def total_infra_length(self):
        """
        Compute total length of all infrastructures linked to this building.
        """
        return sum(infra.length for infra in self.list_infra)

    def __repr__(self):
        return (
            f"Building(id={self.building_id}, "
            f"nb_houses={self.nb_houses}, "
            f"nb_infra={len(self.list_infra)})"
        )
