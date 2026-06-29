package chessGameProject;

public class Pawan extends Piece{
	private boolean b;
	public Pawan(Color c) {
		super(c);
		value=1;
		first=true;
	}
	public boolean legalMove(Piece[][] board, Position from, Position to) {
		return (isMovingForward(board,from,to)&&//validates moving forward
				isNotBlocked(board,from,to)&&//validates clear path 
				isSameColumn(from,to)&&//validates correct movement in columns
				isMoving1or2squaers(from,to))//validates correct movement in rows
				||canEat(board,from,to);//is allowed to eat and will eat
	}
	private boolean isMovingForward(Piece [][] board, Position from , Position to) {
		int difference= from.getRow()-to.getRow();
		if(difference ==0)
			return false;
		return (this.color==Color.WHITE)? difference>0:difference<0;
	}
	public boolean canEat(Piece[][] board, Position from,Position to) {
		int rowDiff= to.getRow()-from.getRow();
		int colDiff= Math.abs(from.getColumn()-to.getColumn());
		int forward=(this.color==Color.WHITE)? -1:1;
		if(rowDiff != forward || colDiff != 1)
			return false;
		Piece destination= board [to.getRow()][to.getColumn()];
		return destination != null && destination.color != this.color;
	}
	private boolean isNotBlocked(Piece[][] board, Position from , Position to ) {
		if(from.getRow()==0||from.getRow()==7)
			return false;
		int up=(this.color==Color.WHITE)? -1:1;
		return board[from.getRow()+up][from.getColumn()]==null
				&&(board[to.getRow()][to.getColumn()]==null);// checks destination and in between  
	}
	private boolean isSameColumn(Position from,Position to) {
		return (from.getColumn()==to.getColumn());
	}
	private boolean isMoving1or2squaers(Position from,Position to) {
		int difference= Math.abs(from.getRow()-to.getRow());
		return(first&&difference==2 //difference can only be 2 if it is a pawan's first move
				|| difference == 1);//dosen't depend on first move
	}
	public String toString() {
		return (this.color==Color.WHITE)?"P":"p";
	}
	/*private boolean canEnpusant() {// complete later
		return false;
	}*/
}
