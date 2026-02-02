# core/world.py
from typing import NewType, Any, Dict, Iterable, Type
from core.ecs import System, EntityId

EntityId = NewType("EntityId", int)

class World:
    def __init__(self) -> None:
        self._next_entity_id: EntityId = 1
        self._components: Dict[type, Dict[EntityId, Any]] = {}
        self._systems: list[System] = []

    def create_entity(self) -> EntityId:
        eid = self._next_entity_id
        self._next_entity_id += 1
        return eid

    def add_component(self, eid: EntityId, component: Any) -> None:
        ctype = type(component)
        self._components.setdefault(ctype, {})[eid] = component

    def get_component(self, eid: EntityId, ctype: Type[Any]) -> Any | None:
        return self._components.get(ctype, {}).get(eid)

    def components_of_type(self, ctype: Type[Any]) -> Dict[EntityId, Any]:
        return self._components.get(ctype, {})

    def query(self, *ctypes: Type[Any]) -> Iterable[tuple[EntityId, list[Any]]]:
        if not ctypes:
            return []
        first = self.components_of_type(ctypes[0])
        for eid in first.keys():
            comps = []
            ok = True
            for ct in ctypes:
                comp = self._components.get(ct, {}).get(eid)
                if comp is None:
                    ok = False
                    break
                comps.append(comp)
            if ok:
                yield eid, comps

    def add_system(self, system: System) -> None:
        self._systems.append(system)

    def update(self, dt: float) -> None:
        for s in self._systems:
            s.update(self, dt)
    
    def destroy_entity(self, eid: EntityId) -> None:
        """Удаляет все компоненты сущности."""
        for comp_type, comp_dict in self._components.items():
            comp_dict.pop(eid, None)