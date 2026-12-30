// The README lets you pick another unit right after yours dies; the script never told the selector about the death.
{const d=Classes.Unit.prototype.death;Classes.Unit.prototype.death=function(){const mine=this.m_mode==='USER';d.call(this);if(mine){GameObject.Find('StageManager').GetComponent('StageManager').SelectedUnitDead();GameObject.Find('MainCamera').GetComponent('UnitSelect').ChangeSelected(false);GameObject.Find('StageManager').GetComponent('StageManager').AllRedCircleDelete()}}}

{const P=Classes.StageManager.prototype,st=P.Start;P.Start=function(){st.call(this);for(const g of this.m_listEvolutionObserverContainer){const s=g.GetComponentInChildren('SkeletonAnimation');s.skeletonDataAsset=asset('U_EvObserver:1')}}}
