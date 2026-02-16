import React, { useEffect, useRef, useState } from "react";
import { PlatformNavigation } from "../components/PlatformNavigation";
import { assetUrl } from "../utils/assets";

export type Boat = {
	id: number;
	x: number;
	speed: number;
	color: string;
	created: number;
	contributor: { name: string; avatar: string; github: string };
	vy: number;
	y: number;
	jumpTargetX?: number;
	jumpStartX?: number;
	jumpStartY?: number;
	jumpT?: number;
	jumpDuration?: number;
};

const COMMUNITY_LIST = [
	{
		image: assetUrl("images/flood/2001_June_Southeast_Tropical_Storm_Allison_02.png"),
		name: "Houston, TX",
		description:
			"Severe flooding from Tropical Storm Allison impacted thousands of homes and businesses.",
		link: "/dashboard",
	},
	{
		image: assetUrl("images/flood/2008_September_Galveston_Island_Hurricane_Ike_01.png"),
		name: "Galveston, TX",
		description:
			"Hurricane Ike brought storm surge and widespread flooding to coastal communities.",
		link: "/dashboard",
	}
];

// SECTION_LIST stays above the component
const SECTION_LIST = [
	{ id: "user", label: "What Can You Do" },
	{ id: "features", label: "Features" },
	{ id: "research-projects", label: "Research Projects" }, // Added
	{ id: "communities", label: "Focus Communities" }
];

const LandingPage: React.FC = () => {
	const heroRef = useRef<HTMLDivElement>(null);
	const [heroDarken, setHeroDarken] = useState(0);
	const rafRef = useRef<number | null>(null);
	const [activeSectionIdx, setActiveSectionIdx] = useState(0);
	const communityRefs = useRef<(HTMLDivElement | null)[]>([]);
	const sectionRefs = useRef<(HTMLDivElement | null)[]>([]);

	// Add authentication state
	const [isLoggedIn, setIsLoggedIn] = useState(false);
	useEffect(() => {
		// Check for a token in localStorage (customize as needed)
		const checkAuth = () => setIsLoggedIn(!!localStorage.getItem("authToken"));
		checkAuth();
		window.addEventListener("storage", checkAuth);
		window.addEventListener("popstate", checkAuth); // Listen for browser navigation
		return () => {
			window.removeEventListener("storage", checkAuth);
			window.removeEventListener("popstate", checkAuth);
		};
	}, []);

	// Darken effect for hero background (optimized)
	useEffect(() => {
		const handleDarken = () => {
			if (!heroRef.current) return;
			const rect = heroRef.current.getBoundingClientRect();
			const windowHeight = window.innerHeight;
			// visible: 1 when hero fully in view, 0 when fully out of view
			const visible = Math.max(0, Math.min(1, 1 - Math.abs(rect.top) / windowHeight));
			// As user scrolls away, darken increases (0 = no darken, 0.7 = max darken)
			setHeroDarken(1 - visible);
		};
		const onScroll = () => {
			if (rafRef.current) cancelAnimationFrame(rafRef.current);
			rafRef.current = requestAnimationFrame(handleDarken);
		};
		window.addEventListener("scroll", onScroll);
		handleDarken();
		return () => {
			window.removeEventListener("scroll", onScroll);
			if (rafRef.current) cancelAnimationFrame(rafRef.current);
		};
	}, []);

	// Section scroll map logic
	useEffect(() => {
		const handleScroll = () => {
			const scrollY = window.scrollY + window.innerHeight / 2;
			let foundIdx = -1; // Default: no section highlighted
			for (let i = 0; i < SECTION_LIST.length; i++) {
				const ref = sectionRefs.current[i];
				if (ref) {
					const top = ref.getBoundingClientRect().top + window.scrollY;
					const bottom = top + ref.offsetHeight;
					if (scrollY >= top && scrollY < bottom) {
						foundIdx = i;
						break;
					}
				}
			}
			// If at the very bottom of the page, highlight no section
			const atBottom = (window.innerHeight + window.scrollY) >= (document.body.offsetHeight - 2);
			if (atBottom) {
				setActiveSectionIdx(-1);
			} else {
				setActiveSectionIdx(foundIdx);
			}
		};
		window.addEventListener("scroll", handleScroll);
		handleScroll();
		return () => window.removeEventListener("scroll", handleScroll);
	}, []);

	// Feature data array
	const features = [
		{
			image: assetUrl("images/flood/2001_June_Southeast_Tropical_Storm_Allison_01.png"),
			title: "AI Flood Simulation",
			description:
				"Upload a photo and see realistic AI-generated flood scenarios for your city or neighborhood.",
			link: "",
			tags: ["in progress"],
		},
		{
			image: assetUrl("images/infographic-hero.png"),
			title: "Custom Infographics",
			description:
				"Generate shareable infographics to communicate flood risk and preparedness.",
			link: "/infographicsgenerator",
			tags: ["new"],
		},
		{
			image: assetUrl("images/landingback.jpeg"),
			title: "Real Flood Data Explorer",
			description: "Explore historical flood events and data for your region.",
			link: "/infographicsgenerator",
			tags: ["new"],
		},
		{
			image: assetUrl("images/minimalist.jpg"),
			title: "Community Stories",
			description:
				"Read and share real stories of resilience and recovery from floods.",
			link: "/dashboard",
			tags: ["in progress"],
		},
	];

	// Tag badge component
	const TagBadge = ({ tag }: { tag: string }) => (
		<span
			style={{
				display: "inline-block",
				background: tag === "new" ? "#22c55e" : "#fbbf24",
				color: tag === "new" ? "#fff" : "#7c4700",
				fontWeight: 700,
				fontSize: 12,
				borderRadius: 8,
				padding: "2px 10px",
				marginLeft: 8,
				marginRight: 2,
				textTransform: "uppercase",
				letterSpacing: 0.5,
			}}
		>
			{tag}
		</span>
	);

	// --- Contributors for Sailboats ---
	const contributorList = [
		{ name: "Andres Ramirez Molina", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Andrew Hahn", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Fabricio Gutierrez Juarez", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Joshua Hargrave", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Julian Garcia", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Michal Zajac", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Dr. Shenglin Li", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Dr. Taha Hassan", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Dr. Jiaqi Gong", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Connor Barbaccia", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Connor Kulawiak", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Caleb Erickson", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Nathan Hubbel", avatar: assetUrl("images/default-user.png"), github: "#" },
		{ name: "Jiacheng Cao", avatar: assetUrl("images/default-user.png"), github: "#" },
	];

	// AnimatedRiver component
	const AnimatedRiver: React.FC<{ active: boolean }> = ({ active }) => {
		const [offset, setOffset] = useState(0);
		const containerRef = useRef<HTMLDivElement>(null);
		const [svgWidth, setSvgWidth] = useState(900);
		type Boat = {
			id: number;
			x: number;
			speed: number;
			color: string;
			created: number;
			contributor: { name: string; avatar: string; github: string };
			vy: number;
			y: number;
			jumpTargetX?: number;
			jumpStartX?: number;
			jumpStartY?: number;
			jumpT?: number;
			jumpDuration?: number;
		};
		const [boats, setBoats] = useState<Boat[]>([]);
		const [sinkingBoats, setSinkingBoats] = useState<{ id: number; t: number }[]>([]);
		const contributorQueue = useRef(contributorList.map((_, i) => i));
		const activeContributorIndices = useRef<Set<number>>(new Set());
		const [spouts, setSpouts] = useState<{ x: number; t: number }[]>([]);

		// Animation frame
		useEffect(() => {
			if (!active) return;
			let frame: number;
			const animate = () => {
				setOffset((o) => o - 1.2);
				setBoats((prev) => {
					let updated = prev.map((b) => {
						if (b.jumpTargetX !== undefined && b.jumpT !== undefined && b.jumpDuration !== undefined) {
							// Parabolic jump to target
							const t = (b.jumpT ?? 0) + 1;
							const T = b.jumpDuration;
							const x = (b.jumpStartX ?? b.x) + ((b.jumpTargetX - (b.jumpStartX ?? b.x)) * t) / T;
							// Bell curve: y = h * 4 * (t/T) * (1-t/T)
							const h = -70 - Math.abs(b.jumpTargetX - (b.jumpStartX ?? b.x)) * 0.18; // higher for further
							const y = (b.jumpStartY ?? 0) + h * 4 * (t / T) * (1 - t / T);
							if (t >= T) {
								return { ...b, x: b.jumpTargetX, y: 0, vy: 0, jumpTargetX: undefined, jumpStartX: undefined, jumpStartY: undefined, jumpT: undefined, jumpDuration: undefined };
							}
							return { ...b, x, y, vy: 0, jumpT: t };
						}
						// Normal gravity and movement
						const xOnWave = b.x + offset;
						const riverY = riverWave(xOnWave);
						const boatY = riverY - 14 + (b.y ?? 0);
						if (boatY >= riverY - 14) {
							return { ...b, x: b.x + b.speed, vy: 0, y: 0 };
						}
						let vy = (b.vy ?? 0) + 0.45;
						let y = (b.y ?? 0) + vy;
						return { ...b, x: b.x + b.speed, vy, y };
					});

					// Check for landings: if a boat is falling and overlaps another boat in front, sink the front boat
					for (let i = 0; i < updated.length; i++) {
						const jumper = updated[i];
						if (jumper.vy > 0 && jumper.y > -10) { // falling and close to wave
							// Find the next boat in front (higher x, not self, not already sinking)
							const targets = updated.filter(
								b => b.id !== jumper.id && b.x > jumper.x && !sinkingBoats.some(s => s.id === b.id)
							);
							if (targets.length) {
								targets.sort((a, b) => a.x - b.x);
								const target = targets[0];
								if (Math.abs(target.x - jumper.x) < 40 && Math.abs((target.y ?? 0) - (jumper.y ?? 0)) < 32) {
									// Landed on target: sink target, reset jumper to wave
									setSinkingBoats((prev) => [...prev, { id: target.id, t: Date.now() }]);
									// Move target's contributor to front of queue
									const idx = contributorList.findIndex(c => c.name === target.contributor.name);
									if (idx !== -1) {
										contributorQueue.current = [idx, ...contributorQueue.current.filter(i => i !== idx)];
										activeContributorIndices.current.delete(idx);
									}
									// Remove the sunk boat from updated
									updated = updated.filter(b => b.id !== target.id);
									// Snap jumper to wave
									updated = updated.map(b => b.id === jumper.id ? { ...b, y: 0, vy: 0 } : b);
								}
							}
						}
					}
					return updated.filter((b) => {
						if (b.x < svgWidth + 80) return true;
						const idx = contributorList.findIndex((c) => c.name === b.contributor.name);
						if (idx !== -1) activeContributorIndices.current.delete(idx);
						return false;
					});
				});
				frame = requestAnimationFrame(animate);
			};
			frame = requestAnimationFrame(animate);
			return () => cancelAnimationFrame(frame);
		}, [svgWidth, sinkingBoats, active]);

		// Sinking animation cleanup
		useEffect(() => {
			if (!sinkingBoats.length) return;
			const interval = setInterval(() => {
				setSinkingBoats((prev) => prev.filter((s) => Date.now() - s.t < 700));
			}, 120);
			return () => clearInterval(interval);
		}, [sinkingBoats]);

		// Boat spawner with contributor queue
		useEffect(() => {
			if (!active) return;
			// Spawn a boat for every contributor at once
			setBoats(
				contributorList.map((contributor, idx) => ({
					id: idx,
					x: 60 + idx * 90, // space boats out horizontally
					speed: 1.2 + Math.random() * 0.7,
					color: Math.random() > 0.5 ? "#fff" : "#fbbf24",
					created: Date.now(),
					contributor,
					vy: 0,
					y: 0,
				}))
			);
			// No respawn logic needed
			return () => setBoats([]);
		}, [active, svgWidth]);

		// Update SVG width on resize
		useEffect(() => {
			const updateWidth = () => {
				if (containerRef.current) {
					setSvgWidth(containerRef.current.offsetWidth);
				} else {
					setSvgWidth(window.innerWidth);
				}
			};
			updateWidth();
			window.addEventListener("resize", updateWidth);
			return () => window.removeEventListener("resize", updateWidth);
		}, []);

		// Move the river down so the bottom is flush with the SAIL Lab image (400px)
		const svgHeight = 400;
		const riverBaseY = svgHeight; // bottom of SVG
		const riverWave = (x: number) =>
			riverBaseY - 130 - (18 * Math.sin(x / 38) + 8 * Math.sin(x / 12));
		// The -100 sets the average wave height higher, so the trough is further above the bottom.
		// with the bottom of the SVG, and the crests go up from there.

		const getPath = () => {
			const width = svgWidth;
			let path = `M 0 ${riverWave(offset)} `;
			for (let x = 0; x <= width; x += 2) {
				const y = riverWave(x + offset);
				path += `L ${x} ${y} `;
			}
			path += `L ${width} ${riverBaseY} L 0 ${riverBaseY} Z`;
			return path;
		};

		// Water spout click handler
		const handleRiverClick = (e: React.MouseEvent<SVGSVGElement, MouseEvent>) => {
			const svg = e.currentTarget;
			const pt = (svg as any).createSVGPoint();
			pt.x = e.clientX;
			pt.y = e.clientY;
			const cursor = pt.matrixTransform(svg.getScreenCTM()?.inverse());

			let minDist = Infinity;
			let closestId: number | null = null;
			let jumperBoat: Boat | null = null;

			boats.forEach((b) => {
				const dist = Math.abs(cursor.x - b.x);
				if (dist < minDist) {
					minDist = dist;
					closestId = b.id;
					jumperBoat = b;
				}
			});

			if (closestId !== null && minDist < 60 && jumperBoat !== null) {
				// Old behavior: just jump up if clicked near a boat
				setBoats((prev) =>
					prev.map((b) =>
						b.id === closestId ? { ...b, vy: -16, y: -8 } : b
					)
				);
				setSpouts((prev) => [...prev, { x: cursor.x, t: Date.now() }]);
			}
		};


		// Clean up old spouts
		useEffect(() => {
			if (!spouts.length) return;
			const interval = setInterval(() => {
				setSpouts((prev) => prev.filter((s) => Date.now() - s.t < 500));
			}, 120);
			return () => clearInterval(interval);
		}, [spouts]);

		// Update boat positions based on wave function
		useEffect(() => {
			setBoats((prev) =>
				prev.map((b) => {
					const xOnWave = b.x + offset;
					const riverY = riverWave(xOnWave);
					const boatY = riverY - 14 + (b.y ?? 0);
					// Snap to wave if below
					if (boatY >= riverY - 14) {
						return { ...b, y: 0, vy: 0 };
					}
					return b;
				})
			);
		}, [offset, riverWave]);

		// Drag-and-drop logic removed

		// Mouse/touch event handlers for dragging
		const Sailboat = ({
			x,
			y,
			color,
			id,
			contributor,
		}: {
			x: number;
			y: number;
			color: string;
			id: number;
			contributor: { name: string; avatar: string; github: string };
		}) => {
			const sinking = sinkingBoats.some(s => s.id === id);
			return (
				<a
					key={id}
					href={contributor.github}
					target="_blank"
					rel="noopener noreferrer"
					style={{ textDecoration: "none", cursor: "pointer" }}
					tabIndex={0}
					aria-label={`View ${contributor.name}'s GitHub`}
				>
					<g
						transform={`translate(${x},${y}) scale(1,${sinking ? 1 - Math.min(1, (Date.now() - sinkingBoats.find(s => s.id === id)?.t!) / 700) : 1})`}
						style={{ pointerEvents: "auto", opacity: sinking ? 0.5 : 1 }}
					>
						{/* Boat body (bigger) */}
						<rect x={-16} y={0} width={32} height={12} rx={4} fill="#2563eb" />
						{/* Sails (bigger) */}
						<polygon points="0,0 0,-44 20,0" fill={color} />
						<polygon points="0,0 0,-32 -16,0" fill="#b6d4f7" />
						{/* Avatar (circle) */}
						<foreignObject x={-18} y={-62} width={36} height={36}>
							<img
								src={contributor.avatar}
								alt={contributor.name}
								style={{
									width: 36,
									height: 36,
									borderRadius: "50%",
									border: "2.5px solid #fff",
									boxShadow: "0 2px 8px #0002",
									background: "#eee",
									objectFit: "cover",
								}}
							/>
						</foreignObject>
						{/* Name (SVG text, centered) */}
						<text
							x={0}
							y={-68}
							textAnchor="middle"
							fontSize="13"
							fontWeight="bold"
							fill="#1e293b"
							style={{ fontFamily: "sans-serif", textShadow: "0 2px 8px #fff8" }}
						>
							{contributor.name}
						</text>
					</g>
				</a>
			);
		};

		// Add pointer events to SVG for drag
		return (
			<div
				ref={containerRef}
				style={{
					position: "absolute",
					top: 0,
					left: 0,
					right: 0,
					bottom: 0,
					width: "100vw",
					height: svgHeight,
					pointerEvents: "none",
					zIndex: 1,
				}}
			>
				<svg
					width={svgWidth}
					height={svgHeight}
					viewBox={`0 0 ${svgWidth} ${svgHeight}`}
					style={{ display: "block", width: "100%", height: svgHeight }}
					pointerEvents="auto"
					onClick={handleRiverClick}
				>
					<path d={getPath()} fill="#2563eb" fillOpacity={0.7} />
					<path d={getPath()} fill="#b6d4f7" fillOpacity={0.3} />
					{/* Water spouts */}
					{spouts.map((s, i) => {
						const age = (Date.now() - s.t) / 500;
						if (age > 1) return null;
						const spoutHeight = 60 * (1 - age);
						return (
							<g key={i}>
								<rect
									x={s.x - 3}
									y={riverWave(s.x + offset) - spoutHeight}
									width={6}
									height={spoutHeight}
									rx={3}
									fill="#38bdf8"
									fillOpacity={0.7}
								/>
								<ellipse
									cx={s.x}
									cy={riverWave(s.x + offset) - spoutHeight}
									rx={10 - 8 * age}
									ry={6 - 5 * age}
									fill="#bae6fd"
									fillOpacity={0.7}
								/>
							</g>
						);
					})}
					{/* Sailboats */}
					{boats.map((boat) => {
						// Lower the boats by 10px so they sit more naturally on the river
						const y = riverWave(boat.x + offset) - 12 + (boat.y ?? 0);
						return (
							<Sailboat
								key={boat.id}
								x={boat.x}
								y={y}
								color={boat.color}
								id={boat.id}
								contributor={boat.contributor}
							/>
						);
					})}
				</svg>
			</div>
		);
	};

	// Add modal state for feature and project cards
	const [modalContent, setModalContent] = useState<null | { title: string; description: string; image: string; link: string }>(null);
	// Contributors section activation on scroll
	const [contributorsActive, setContributorsActive] = useState(false);
	const contributorsSectionRef = useRef<HTMLDivElement | null>(null);
	useEffect(() => {
		const onScroll = () => {
			if (!contributorsSectionRef.current) return;
			const rect = contributorsSectionRef.current.getBoundingClientRect();
			const windowHeight = window.innerHeight;
			// Activate if at least 40% of the section is visible
			if (rect.top < windowHeight * 0.6 && rect.bottom > windowHeight * 0.2) {
				setContributorsActive(true);
			} else {
				setContributorsActive(false);
			}
		};
		window.addEventListener("scroll", onScroll);
		onScroll();
		return () => window.removeEventListener("scroll", onScroll);
	}, []);

	return (
		<div
			style={{
				minHeight: "100vh",
				width: "100%",
				background: "#f8fafc",
				fontFamily: "sans-serif",
				position: "relative",
			}}
		>
			<PlatformNavigation />
			{/* Vertical Scroll Map Sidebar */}
			<nav
				aria-label="Section navigation"
				style={{
					position: "fixed",
					top: "50%",
					left: 32,
					transform: "translateY(-50%)",
					zIndex: 2000,
					display: "flex",
					flexDirection: "column",
					alignItems: "center",
					gap: 24,
				}}
			>
				{SECTION_LIST.map((section, idx) => (
					<button
						key={section.id}
						aria-label={section.label}
						onClick={() => {
							const ref = sectionRefs.current[idx];
							if (ref)
								ref.scrollIntoView({ behavior: "smooth", block: "start" });
						}}
						style={{
							background: idx === activeSectionIdx ? "#2563eb" : "#e0e7ef",
							border:
								idx === activeSectionIdx
									? "3px solid #2563eb"
									: "2px solid #cbd5e1",
							width: 18,
							height: 18,
							borderRadius: "50%",
							margin: 0,
							padding: 0,
							outline: "none",
							boxShadow:
								idx === activeSectionIdx
									? "0 0 0 5px #2563eb22"
									: undefined,
							transition: "background 0.2s, border 0.2s, box-shadow 0.2s",
							cursor: "pointer",
							display: "flex",
							alignItems: "center",
							justifyContent: "center",
							// If no section is active, remove highlight from all
							opacity: activeSectionIdx === -1 ? 0.6 : 1,
						}}
					>
						<span
							style={{
								position: "absolute",
								left: 28,
								color:
									idx === activeSectionIdx ? "#2563eb" : "#64748b",
								fontWeight: idx === activeSectionIdx ? 700 : 500,
								fontSize: 15,
								background: "#fff",
								padding: "2px 10px",
								borderRadius: 8,
								boxShadow:
									idx === activeSectionIdx
										? "0 2px 8px #2563eb22"
										: undefined,
								opacity: idx === activeSectionIdx ? 1 : 0.7,
								pointerEvents: "none",
								whiteSpace: "nowrap",
							}}
						>
							{section.label}
						</span>
					</button>
				))}
			</nav>

			{/* Top Bar */}
			<div
				style={{
					position: "sticky",
					top: 0,
					background: "#ffffffdd",
					backdropFilter: "blur(6px)",
					zIndex: 1000,
					padding: "1rem 2rem",
					display: "flex",
					justifyContent: "flex-end",
					boxShadow: "0 1px 4px rgba(0,0,0,0.05)",
				}}
			>
				{isLoggedIn ? (
					<button
						style={{
							background: "#e5e7eb",
							color: "#64748b",
							padding: "0.5rem 1rem",
							borderRadius: "999px",
							border: "none",
							fontWeight: 600,
							cursor: "pointer",
							opacity: 0.7,
						}}
						onClick={() => {
							localStorage.removeItem("authToken");
							setIsLoggedIn(false);
						}}
					>
						Sign Out
					</button>
				) : (
					<button
						style={{
							background: "#2563eb",
							color: "#fff",
							padding: "0.5rem 1rem",
							borderRadius: "999px",
							border: "none",
							fontWeight: 600,
							cursor: "pointer",
						}}
						onClick={() => {
							window.location.href = "/login";
						}}
					>
						Log In
					</button>
				)}
			</div>

			{/* Hero Section with Image and Card */}
			<div
				ref={heroRef}
				id="hero"
				style={{
					backgroundImage: `url("${assetUrl("images/landingback.png")}")`,
					backgroundRepeat: "no-repeat",
					backgroundSize: "cover",
					backgroundPosition: "center",
					height: "100vh",
					display: "flex",
					alignItems: "center",
					justifyContent: "center",
					position: "relative",
					transition: "background-size 0.3s cubic-bezier(.4,0,.2,1)",
				}}
			>
				{/* Dark overlay that increases as you scroll away */}
				<div
					style={{
						position: "absolute",
						top: 0,
						left: 0,
						width: "100%",
						height: "100%",
						background: `rgba(30,41,59,${0.0 + 0.7 * heroDarken})`,
						pointerEvents: "none",
						zIndex: 1,
						transition: "background 0.3s cubic-bezier(.4,0,.2,1)",
					}}
				/>
				<div
					style={{
						background: "rgba(255, 255, 255, 0.85)",
						padding: "2rem 3rem",
						borderRadius: "1rem",
						boxShadow: "0 4px 20px rgba(0,0,0,0.2)",
						maxWidth: 750,
						minWidth: 340,
						border: "3px solid #373a43",
						textAlign: "center",
						position: "relative",
						zIndex: 2,
					}}
				>
					<h1 style={{ fontSize: "2.5rem", marginBottom: "0.5rem" }}>
						FLAI Project
					</h1>
					<p
						style={{
							fontSize: "1.1rem",
							color: "#334155",
							marginBottom: 24,
						}}
					>
						Flood Learning and AI Insights for Resilience
					</p>
					<h2
						style={{
							fontSize: "1.4rem",
							marginBottom: "0.5rem",
							color: "#1e293b",
						}}
					>
						Our Mission
					</h2>
					<p
						style={{
							fontSize: "1.1rem",
							color: "#475569",
							lineHeight: 1.7,
						}}
					>
						FLAI aims to empower communities and governments with AI-powered flood
						prediction, risk communication, and response planning tools. Our goal is
						to provide accessible, interpretable insights from diverse data
						sources—satellite imagery, hydrological records, social media, and
						more—to help protect lives and infrastructure.
					</p>
				</div>
			</div>
			{/* User Perspective Section */}
			<section
				ref={(el) => (sectionRefs.current[0] = el as HTMLDivElement)}
				id="user"
				style={{
					padding: "5rem 2rem 4rem 2rem",
					maxWidth: 1200,
					margin: "0 auto",
					display: "flex",
					flexDirection: "column",
					alignItems: "center",
					justifyContent: "center",
					textAlign: "center",
					width: "100%",
				}}
			>
				<div
					style={{
						background: "linear-gradient(135deg, #f8fafc 60%, #e0edfa 100%)",
						borderRadius: 28,
						boxShadow: "0 4px 24px 0 rgba(31, 38, 135, 0.08)",
						padding: "2.5rem 2rem 2rem 2rem",
						margin: "0 auto",
						maxWidth: 1000,
						border: "2.5px solid #e0e7ef",
						display: "flex",
						flexDirection: "column",
						alignItems: "center",
						justifyContent: "center",
						width: "100%",
						gap: 32,
					}}
				>
					<h2
						style={{
							fontSize: "2rem",
							marginBottom: "1.2rem",
							position: "relative",
							zIndex: 1,
							textAlign: "center",
							width: "100%",
						}}
					>
						What Can You Do With FLAI?
					</h2>
					<div
						style={{
							display: "flex",
							flexDirection: "row",
							alignItems: "center",
							justifyContent: "center",
							width: "100%",
							gap: 36,
						}}
					>
						{/* Left: Illustration */}
						<div style={{ flex: 1, minWidth: 260, maxWidth: 400, display: "flex", alignItems: "center", justifyContent: "center" }}>
							<img
								src={assetUrl("images/flaifullscreen.png")}
								alt="FLAI Use Case Illustration"
								style={{ width: "100%", maxWidth: 340, borderRadius: 18, boxShadow: "0 2px 16px #2563eb11" }}
							/>
						</div>
						{/* Right: Details and Use Cases */}
						<div style={{ flex: 2, minWidth: 320, textAlign: "center", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
							<div style={{
								display: "grid",
								gridTemplateColumns: "1fr 1fr",
								gap: 24,
								marginTop: 18,
								justifyItems: "center",
							}}>
								{/* Use Case 1 */}
								<div style={{ display: "flex", alignItems: "flex-start", gap: 14, justifyContent: "center" }}>
									<span style={{ fontSize: 32, color: "#2563eb", marginTop: 2 }}>🌊</span>
									<div>
										<div style={{ fontWeight: 700, fontSize: 17, color: "#1e293b", textAlign: "left" }}>Visualize Flood Scenarios</div>
										<div style={{ color: "#475569", fontSize: 15, marginTop: 2, textAlign: "left" }}>
											See your street, home, or school under different flood depths. Adjust water levels and instantly preview realistic AI-generated images.
										</div>
									</div>
								</div>
								{/* Use Case 2 */}
								<div style={{ display: "flex", alignItems: "flex-start", gap: 14, justifyContent: "center" }}>
									<span style={{ fontSize: 32, color: "#22c55e", marginTop: 2 }}>📊</span>
									<div>
										<div style={{ fontWeight: 700, fontSize: 17, color: "#1e293b", textAlign: "left" }}>Generate Custom Infographics</div>
										<div style={{ color: "#475569", fontSize: 15, marginTop: 2, textAlign: "left" }}>
											Create and share infographics about flood risk, preparedness, and recovery tailored to your community.
										</div>
									</div>
								</div>
								{/* Use Case 3 */}
								<div style={{ display: "flex", alignItems: "flex-start", gap: 14, justifyContent: "center" }}>
									<span style={{ fontSize: 32, color: "#fbbf24", marginTop: 2 }}>🗺️</span>
									<div>
										<div style={{ fontWeight: 700, fontSize: 17, color: "#1e293b", textAlign: "left" }}>Explore Real Flood Data</div>
										<div style={{ color: "#475569", fontSize: 15, marginTop: 2, textAlign: "left" }}>
											Dive into historical flood events, maps, and data for your region. Compare past floods and learn from real stories.
										</div>
									</div>
								</div>
								{/* Use Case 4 */}
								<div style={{ display: "flex", alignItems: "flex-start", gap: 14, justifyContent: "center" }}>
									<span style={{ fontSize: 32, color: "#ef4444", marginTop: 2 }}>📢</span>
									<div>
										<div style={{ fontWeight: 700, fontSize: 17, color: "#1e293b", textAlign: "left" }}>Communicate & Prepare</div>
										<div style={{ color: "#475569", fontSize: 15, marginTop: 2, textAlign: "left" }}>
											Share your results with neighbors, family, and local leaders. Access resources to help you prepare, respond, and recover from floods.
										</div>
									</div>
								</div>
							</div>
						</div>
					</div>
				</div>
			</section>
			{/* Features Section */}
			<section
				ref={(el) => (sectionRefs.current[1] = el as HTMLDivElement)}
				id="features"
				style={{
					padding: "5rem 2rem 4rem 2rem",
					maxWidth: 1200,
					margin: "0 auto",
					display: "flex",
					flexDirection: "column",
					alignItems: "center",
					justifyContent: "center",
					textAlign: "center",
					width: "100%",
				}}
			>
				<div
					style={{
						background: "linear-gradient(135deg, #f8fafc 60%, #e0edfa 100%)",
						borderRadius: 28,
						boxShadow: "0 4px 24px 0 rgba(31, 38, 135, 0.08)",
						padding: "2.5rem 4rem 2rem 4rem", // increased left/right padding
						margin: "0 auto",
						maxWidth: 1500, // slightly wider
						border: "2.5px solid #e0e7ef",
						display: "flex",
						flexDirection: "column",
						alignItems: "center",
						justifyContent: "center",
						width: "100%",
						gap: 32,
					}}
				>
					<h2
						style={{
							fontSize: "2rem",
							marginBottom: "1.2rem",
							position: "relative",
							zIndex: 1,
							textAlign: "center",
							width: "100%",
						}}
					>
						Features
					</h2>
					<div
						style={{
							display: "grid",
							gridTemplateColumns: "repeat(4, 1fr)",
							gap: 32,
							justifyContent: "center",
							position: "relative",
							zIndex: 1,
							width: "100%",
						}}
					>
						{features.map((feature) => (
							<div
								key={feature.title}
								style={{
									cursor: "pointer",
									background: "#fff",
									borderRadius: 18,
									boxShadow: "0 2px 16px 0 rgba(31, 38, 135, 0.09)",
									maxWidth: 320,
									minWidth: 260,
									flex: "1 1 260px",
									transition: "transform 0.18s, box-shadow 0.18s",
									border: "2.5px solid #e0e7ef",
									display: "flex",
									flexDirection: "column",
									alignItems: "center",
									padding: "1.5rem 1.2rem 1.2rem 1.2rem",
									position: "relative",
									outline: "none",
									userSelect: "none",
									boxSizing: "border-box",
									minHeight: 340,
									justifyContent: "flex-start"
								}}
								tabIndex={0}
								onKeyDown={(e) => {
									if (e.key === "Enter" || e.key === " ") {
										setModalContent({
											title: feature.title,
											description: feature.description,
											image: feature.image,
											link: feature.link
										});
									}
								}}
							>
								<img
									src={feature.image}
									alt={feature.title}
									style={{
										width: "100%",
										height: 140,
										objectFit: "cover",
										borderRadius: 12,
										marginBottom: 18,
										boxShadow: "0 2px 8px #0001",
									}}
								/>
								<div
									style={{
										display: "flex",
										alignItems: "center",
										justifyContent: "center",
										marginBottom: 6,
									}}
								>
									<span
										style={{
											fontWeight: 700,
											fontSize: 18,
											color: "#1e293b",
										}}
									>
										{feature.title}
									</span>
									{feature.tags.map((tag) => (
										<TagBadge tag={tag} key={tag} />
									))}
								</div>
								<div
									style={{
										color: "#475569",
										fontSize: 15,
										marginBottom: 10,
										minHeight: 48,
									}}
								>
									{feature.description}
								</div>
								<div style={{ flex: 1 }} />
								<a
									href={feature.link}
									style={{
										color: "#2563eb",
										fontWeight: 600,
										fontSize: 15,
										textDecoration: "underline",
										marginTop: 16,
										letterSpacing: 0.2,
										cursor: "pointer",
										display: "inline-block",
										alignSelf: "stretch",
										textAlign: "center"
									}}
									onClick={e => {
										e.preventDefault();
										setModalContent({
											title: feature.title,
											description: feature.description,
											image: feature.image,
											link: feature.link
										});
									}}
									tabIndex={-1}
								>
									Learn more
								</a>
							</div>
						))}
					</div>
				</div>
			</section>
			{/* Research Projects Section */}
			<section
				ref={(el) => (sectionRefs.current[2] = el as HTMLDivElement)}
				id="research-projects"
				style={{
					padding: "4rem 2rem 4rem 2rem",
					maxWidth: 1100,
					margin: "0 auto",
					borderRadius: 32,
					background: "linear-gradient(135deg, #f0f6ff 0%, #e0edfa 100%)",
					boxShadow: "0 8px 32px 0 rgba(31, 38, 135, 0.07)",
					position: "relative",
					marginBottom: 48,
					marginTop: 48,
				}}
			>
				<h2
					style={{
						fontSize: "2rem",
						textAlign: "center",
						marginBottom: 32,
						fontWeight: 800,
						color: "#1e293b",
						position: "relative",
						zIndex: 1,
					}}
				>
					Research Projects
				</h2>
				<div
					style={{
						display: "grid",
						gridTemplateColumns: "repeat(auto-fit, minmax(320px, 1fr))",
						gap: 36,
					}}
				>
					{[
						{
							title: "Unifying Flood-Risk Communication: Empowering Community Leaders through AI-Enhanced, Contextualized Storytelling",
							description:
								"This paper explores how AI-driven storytelling tools can help community leaders communicate flood risk more effectively, tailoring messages to local context and needs.",
							link: "/dashboard",
							image: assetUrl("images/paper1.png"),
						},
						{
							title: "Flood Ontology Construction through Human–AI Collaboration",
							description:
								"A study on building comprehensive flood ontologies by combining human expertise and AI, improving data integration and decision support for flood management.",
							link: "/dashboard",
							image: assetUrl("images/paper2.png"),
						},
					].map((project) => (
						<div
							key={project.title}
							style={{
								background: "#fff",
								borderRadius: 18,
								boxShadow: "0 2px 16px 0 rgba(31, 38, 135, 0.09)",
								padding: "1.5rem 1.2rem 1.2rem 1.2rem",
								display: "flex",
								flexDirection: "column",
								alignItems: "center",
								cursor: "pointer",
								transition: "transform 0.18s, box-shadow 0.18s",
								border: "2.5px solid #e0e7ef",
								minHeight: 340,
								justifyContent: "flex-start"
							}}
							tabIndex={0}
							onKeyDown={(e) => {
								if (e.key === "Enter" || e.key === " ") {
									setModalContent({
										title: project.title,
										description: project.description,
										image: project.image,
										link: project.link
									});
								}
							}}
						>
							<img
								src={project.image}
								alt={project.title}
								style={{
									width: "100%",
									height: 140,
									objectFit: "cover",
									borderRadius: 12,
									marginBottom: 18,
									boxShadow: "0 2px 8px #0001",
								}}
							/>
							<div
								style={{
									fontWeight: 700,
									fontSize: 18,
									color: "#1e293b",
									marginBottom: 8,
									textAlign: "center",
								}}
							>
								{project.title}
							</div>
							<div
								style={{
									color: "#475569",
									fontSize: 15,
									marginBottom: 10,
									minHeight: 48,
									textAlign: "center",
								}}
							>
								{project.description}
							</div>
							<div style={{ flex: 1 }} />
							<a
								href={project.link}
								style={{
									color: "#2563eb",
									fontWeight: 600,
									fontSize: 15,
									textDecoration: "underline",
									marginTop: 16,
									letterSpacing: 0.2,
									cursor: "pointer",
									display: "inline-block",
									alignSelf: "stretch",
									textAlign: "center"
								}}
								onClick={e => {
									e.preventDefault();
									setModalContent({
										title: project.title,
										description: project.description,
										image: project.image,
										link: project.link
									});
								}}
								tabIndex={-1}
							>
								Learn more
							</a>
						</div>
					))}
				</div>
			</section>
			{/* Communities Impacted Section (UA Stories style) */}
			<section
				ref={(el) => (sectionRefs.current[3] = el as HTMLDivElement)}
				id="communities"
				style={{
					background: "#f8fafc",
					padding: "5rem 0 3rem 0",
					position: "relative",
					textAlign: "center",
					marginTop: 48,
				}}
			>
				<div
					style={{
						maxWidth: 1100,
						margin: "0 auto",
						padding: "0 2rem",
						position: "relative",
						display: "flex",
						flexDirection: "column",
						alignItems: "center",
					}}
				>
					<h2
						style={{
							fontSize: 38,
							fontWeight: 800,
							color: "#1e293b",
							marginBottom: 40,
							textAlign: "center",
							letterSpacing: -1,
							position: "relative",
							zIndex: 1,
						}}
					>
						Focus Communities
					</h2>
					<div
						style={{
							display: "grid",
							gridTemplateColumns: "repeat(auto-fit, minmax(320px, 1fr))",
							gap: 40,
							justifyItems: "center",
							width: "100%",
						}}
					>
						{COMMUNITY_LIST.map((community, idx) => (
							<div
								key={community.name}
								ref={(el) => (communityRefs.current[idx] = el)}
								style={{
									background: "#fff",
									borderRadius: 22,
									boxShadow: "0 8px 32px 0 rgba(31, 38, 135, 0.13)",
									overflow: "hidden",
									display: "flex",
									flexDirection: "column",
									minHeight: 420,
									transition: "box-shadow 0.2s, transform 0.2s",
									cursor: "pointer",
								}}
								onClick={() => window.open(community.link, "_self")}
								tabIndex={0}
								onKeyDown={(e) => {
									if (e.key === "Enter" || e.key === " ")
										window.open(community.link, "_self");
								}}
							>
								<img
									src={community.image}
									alt={community.name}
									style={{
										width: "100%",
										height: 220,
										objectFit: "cover",
										display: "block",
									}}
								/>
								<div
									style={{
										padding: "2rem 1.5rem 1.5rem 1.5rem",
										flex: 1,
										display: "flex",
										flexDirection: "column",
										justifyContent: "flex-start",
									}}
								>
									<div
										style={{
											fontWeight: 800,
											fontSize: 24,
											color: "#1e293b",
											marginBottom: 14,
											letterSpacing: -0.5,
										}}
									>
										{community.name}
									</div>
									<div
										style={{
											color: "#475569",
											fontSize: 16,
											marginBottom: 18,
											lineHeight: 1.6,
											flex: 1,
										}}
									>
										{community.description}
									</div>
									<div style={{ flex: 1 }} />
									<a
										href={community.link}
										style={{
											color: "#2563eb",
											fontWeight: 700,
											fontSize: 16,
											textDecoration: "underline",
											marginTop: 16,
											letterSpacing: 0.2,
											alignSelf: "stretch",
											textAlign: "center"
										}}
										onClick={(e) => e.stopPropagation()}
										tabIndex={-1}
									>
										Learn more
									</a>
								</div>
							</div>
						))}
					</div>
				</div>
			</section>
			{/* Contributors Section */}
			<section
				ref={el => {
					sectionRefs.current[4] = el as HTMLDivElement;
					contributorsSectionRef.current = el as HTMLDivElement;
				}}
				id="contributors"
				style={{
					background: "#e0edfa",
					padding: 0,
					minHeight: 440,
					width: "100%",
					display: "flex",
					alignItems: "flex-end",
					justifyContent: "center",
					position: "relative",
					overflow: "hidden",
					marginTop: 48,
				}}
			>
				<div
					style={{
						position: "absolute",
						top: 32,
						left: 0,
						width: "100%",
						textAlign: "center",
						zIndex: 4,
					}}
				>
					<h2
						style={{
							fontSize: 38,
							fontWeight: 800,
							color: "#1e293b",
							marginBottom: 24,
							letterSpacing: -1,
							marginTop: 0,
							position: "relative",
							zIndex: 1,
						}}
					>
						Contributors
					</h2>
				</div>
				<div
					style={{
						display: "flex",
						alignItems: "center",
						justifyContent: "center",
						width: "100%",
						maxWidth: 1400, // wider
						minHeight: 400, // taller
						padding: 0, // Remove padding
						position: "relative",
						zIndex: 2,
					}}
				>
					{/* Left: Larger SAIL Lab Image */}
					<div
						style={{
							width: 420, // Larger
							minWidth: 260,
							height: 400, // Taller
							display: "flex",
							alignItems: "center",
							justifyContent: "center",
							marginRight: -40, // Negative margin for overlap
							zIndex: 3,
							padding: 0, // Remove padding
						}}
					>
						<img
							src={assetUrl("images/saillab.png")}
							alt="SAILLab"
							style={{
								width: "100%",
								height: "100%",
								objectFit: "contain",
								display: "block",
							}}
						/>
					</div>
					{/* Right: Animated Sine Wave River */}
					<div
						style={{
							flex: 1,
							height: 320, // Taller river
							position: "relative",
							minWidth: 0,
							display: "flex",
							alignItems: "center",
							zIndex: 2,
						}}
					>
						<AnimatedRiver active={contributorsActive} />
					</div>
				</div>
			</section>

			{/* Modal overlay for feature and project cards */}
			{modalContent && (
				<div
					style={{
						position: "fixed",
						top: 0,
						left: 0,
						width: "100vw",
						height: "100vh",
						background: "rgba(30,41,59,0.72)",
						zIndex: 9999,
						display: "flex",
						alignItems: "center",
						justifyContent: "center",
						transition: "background 0.2s",
					}}
					onClick={() => setModalContent(null)}
				>
					<div
						style={{
							background: "#fff",
							borderRadius: 24,
							boxShadow: "0 8px 48px 0 rgba(31,38,135,0.18)",
							maxWidth: 540,
							width: "90vw",
							padding: "2.5rem 2.2rem 2.2rem 2.2rem",
							position: "relative",
							textAlign: "center",
							animation: "modalPopIn 0.18s cubic-bezier(.4,0,.2,1)",
						}}
						onClick={e => e.stopPropagation()}
					>
						<button
							onClick={() => setModalContent(null)}
							style={{
								position: "absolute",
								top: 18,
								right: 18,
								background: "#e0e7ef",
								border: "none",
								borderRadius: "50%",
								width: 36,
								height: 36,
								fontSize: 22,
								fontWeight: 700,
								color: "#334155",
								cursor: "pointer",
								boxShadow: "0 2px 8px #0001"
							}}
							aria-label="Close modal"
						>
							×
						</button>
						<img
							src={modalContent.image}
							alt={modalContent.title}
							style={{
								width: "100%",
								height: 180,
								objectFit: "cover",
								borderRadius: 16,
								marginBottom: 22,
								boxShadow: "0 2px 8px #0001"
							}}
						/>
						<h2 style={{ fontSize: 28, fontWeight: 800, color: "#1e293b", marginBottom: 12 }}>{modalContent.title}</h2>
						<div style={{ color: "#475569", fontSize: 17, marginBottom: 18, lineHeight: 1.7 }}>{modalContent.description}</div>
						{/* Feature modal: Try Now or In Progress button */}
						{features.some(f => f.title === modalContent.title) ? (
							(() => {
								const feature = features.find(f => f.title === modalContent.title);
								if (feature?.tags.includes("in progress")) {
									return (
										<button
											style={{
												background: "#e5e7eb",
												color: "#64748b",
												fontWeight: 700,
												fontSize: 16,
												border: "none",
												borderRadius: 8,
												padding: "0.7rem 2.2rem",
												marginTop: 8,
												cursor: "not-allowed",
												opacity: 0.7
											}}
											disabled
										>
											In Progress
										</button>
									);
								} else {
									return (
										<a
											href={feature?.link}
											style={{
												background: "#2563eb",
												color: "#fff",
												fontWeight: 700,
												fontSize: 16,
												border: "none",
												borderRadius: 8,
												padding: "0.7rem 2.2rem",
												marginTop: 8,
												textDecoration: "none",
												display: "inline-block",
												letterSpacing: 0.2,
												boxShadow: "0 2px 8px #2563eb22",
												cursor: "pointer"
											}}
											target="_blank"
											rel="noopener noreferrer"
										>
											Try Now
										</a>
									);
								}
							})()
						) : (
							// Project modal: always show Visit Page
							<a
								href={modalContent.link}
								style={{
									color: "#2563eb",
									fontWeight: 700,
									fontSize: 16,
									textDecoration: "underline",
									letterSpacing: 0.2,
								}}
								target="_blank"
								rel="noopener noreferrer"
							>
								Visit page
							</a>
						)}
					</div>
				</div>
			)}
		</div>
	);
};

export default LandingPage;
