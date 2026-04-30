import { useCallback, useEffect, useState } from "react";
import { NavLink, useLocation } from "react-router-dom";
import type { MainMenuItem } from "../types/mainMenu";
import "./MainMenu.css";

export interface MainMenuProps {
  items: readonly MainMenuItem[];
}

function isBranch(item: MainMenuItem): boolean {
  return Boolean(item.children && item.children.length > 0);
}

/** IDs of ancestors that must be expanded for `pathname` to be visible. */
function ancestorIdsForPath(
  nodes: readonly MainMenuItem[],
  pathname: string,
  ancestors: readonly string[] = [],
): readonly string[] | null {
  for (const node of nodes) {
    if (isBranch(node) && node.children) {
      const nested = ancestorIdsForPath(node.children, pathname, [...ancestors, node.id]);
      if (nested) return nested;
    }
    if (!isBranch(node) && node.path === pathname) {
      return ancestors;
    }
  }
  return null;
}

interface MenuItemRowProps {
  item: MainMenuItem;
  expandedIds: ReadonlySet<string>;
  onToggle: (id: string) => void;
  pathname: string;
}

function MenuItemRow({ item, expandedIds, onToggle, pathname }: MenuItemRowProps) {
  const branch = isBranch(item);
  const expanded = expandedIds.has(item.id);

  if (branch && item.children) {
    return (
      <li className="main-menu__item">
        <button
          type="button"
          className="main-menu__branch"
          aria-expanded={expanded}
          onClick={() => onToggle(item.id)}
        >
          <span className="main-menu__chevron" aria-hidden>
            ▸
          </span>
          <span className="main-menu__label">{item.label}</span>
        </button>
        {expanded ? (
          <ul className="main-menu__sublist">
            {item.children.map((child) => (
              <MenuItemRow
                key={child.id}
                item={child}
                expandedIds={expandedIds}
                onToggle={onToggle}
                pathname={pathname}
              />
            ))}
          </ul>
        ) : null}
      </li>
    );
  }

  if (!item.path) {
    return (
      <li className="main-menu__item">
        <span className="main-menu__leaf main-menu__leaf--disabled">{item.label}</span>
      </li>
    );
  }

  return (
    <li className="main-menu__item">
      <NavLink
        to={item.path}
        className={({ isActive }) =>
          isActive ? "main-menu__link main-menu__link--active" : "main-menu__link"
        }
        end
      >
        {item.label}
      </NavLink>
    </li>
  );
}

export function MainMenu({ items }: MainMenuProps) {
  const { pathname } = useLocation();
  const [expandedIds, setExpandedIds] = useState<ReadonlySet<string>>(() => new Set());

  const toggle = useCallback((id: string) => {
    setExpandedIds((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }, []);

  useEffect(() => {
    const ancestors = ancestorIdsForPath(items, pathname);
    if (!ancestors?.length) return;
    setExpandedIds((prev) => new Set([...prev, ...ancestors]));
  }, [items, pathname]);

  return (
    <nav className="main-menu" aria-label="Main menu">
      <ul className="main-menu__list">
        {items.map((item) => (
          <MenuItemRow
            key={item.id}
            item={item}
            expandedIds={expandedIds}
            onToggle={toggle}
            pathname={pathname}
          />
        ))}
      </ul>
    </nav>
  );
}
